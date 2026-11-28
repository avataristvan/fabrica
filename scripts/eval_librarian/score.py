"""Score librarian eval arms against the baseline (stdlib only).

    python3 scripts/eval_librarian/score.py BASELINE.json RESULTS.json [--write]
    python3 scripts/eval_librarian/score.py --gold QUESTIONS.json RESULTS.json [--write]

RESULTS.json holds `arms`, each with `questions[].runs[].relied_on`; one arm must be named
`control` (the unchanged librarian, run next to the arm under test). Questions are paired
with the baseline (or, in gold mode, with QUESTIONS.json: `questions[].gold` / `carriers`)
by `id`. --write stores the scores back into RESULTS.json.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
import tempfile
from collections import Counter

CORE_MIN = 2  # an id is core when at least this many baseline runs cite it
PASS_MIN = 2  # a question passes when at least this many of its runs pass
GOLD_RATIO_PCT = 80  # a plain-path arm passes at >= this percent of the librarian's gold hits

RULE = (
    f"core = ids cited in >= {CORE_MIN} baseline runs; a run passes when it cites >= ceil(|core|/2) "
    f"core ids and every id it cites is in (baseline union | control union); a question passes when "
    f">= {PASS_MIN} of its runs pass"
)

GOLD_RULE = (
    "hits = gold ids cited in >= valid//2+1 of a question's valid runs (invalid runs skipped); "
    f"an arm passes when sum|P & L| >= {GOLD_RATIO_PCT}% of sum|L| (P = arm hits, L = control hits) "
    "and no carrier in L is missing from P; a question with zero valid runs is left out of the control "
    "side for every arm and fails a plain-path arm visibly; sum|L| = 0 leaves the rule undefined (pass: null)"
)


def core_of(runs: list[dict]) -> set[str]:
    counts = Counter(i for r in runs for i in set(r["relied_on"]))
    return {i for i, n in counts.items() if n >= CORE_MIN}


def union_of(runs: list[dict]) -> set[str]:
    return {i for r in runs for i in r["relied_on"]}


def score(baseline: dict, results: dict) -> list[str]:
    arms = {a["arm"]: a for a in results["arms"]}
    if "control" not in arms:
        raise SystemExit("score.py: RESULTS has no arm named 'control'; the rule needs one")
    base = {q["id"]: q for q in baseline["questions"]}
    control = {q["id"]: q for q in arms["control"]["questions"]}
    headers, lines = [], []
    for arm in results["arms"]:
        cells = []
        for q in arm["questions"]:
            assert q["id"] in base and q["id"] in control, f"{arm['arm']}: question {q['id']} not in baseline/control"
            base_runs = base[q["id"]]["runs"]
            core = core_of(base_runs)
            allowed = union_of(base_runs) | union_of(control[q["id"]]["runs"])
            need = math.ceil(len(core) / 2)
            for r in q["runs"]:
                ids = set(r["relied_on"])
                r["core_cited"] = sorted(ids & core)
                r["outside_allowed"] = sorted(ids - allowed)
                r["pass"] = len(r["core_cited"]) >= need and not r["outside_allowed"]
                if not r["pass"]:
                    lines.append(f"  {arm['arm']} {q['id']} run {r['run']}: core {len(r['core_cited'])}/{need}, "
                                 f"outside {r['outside_allowed']}")
            passed = sum(r["pass"] for r in q["runs"])
            question_pass = passed >= PASS_MIN
            q.update(core=sorted(core), core_needed=need, runs_passed=passed, **{"pass": question_pass})
            cells.append(f"{q['id']} {passed}/{len(q['runs'])} {'pass' if question_pass else 'FAIL'}")
        headers.append(f"{arm['arm']}: " + " | ".join(cells))
    results["rule"] = RULE
    return headers + lines


def _gold_hits(q: dict, gold: set[str]) -> None:
    valid = [r for r in q["runs"] if not r.get("invalid")]
    need = len(valid) // 2 + 1
    counts: Counter = Counter()
    for r in q["runs"]:
        r["gold_cited"] = [] if r.get("invalid") else sorted(set(r["relied_on"]) & gold)
        counts.update(r["gold_cited"])
    hits = {i for i in gold if valid and counts[i] >= need}
    q.update(valid_runs=len(valid), invalid_all=not valid, gold_hits=sorted(hits), gold_misses=sorted(gold - hits))


def score_gold(questions: dict, results: dict) -> list[str]:
    arms = {a["arm"]: a for a in results["arms"]}
    if "control" not in arms:
        raise SystemExit("score.py: RESULTS has no arm named 'control'; the rule needs one")
    qmap = {q["id"]: q for q in questions["questions"]}
    for arm in results["arms"]:
        got = {q["id"] for q in arm["questions"]}
        if got != set(qmap):
            raise SystemExit(f"score.py: arm {arm['arm']} questions {sorted(got)} differ from QUESTIONS {sorted(qmap)}")
        for q in arm["questions"]:
            _gold_hits(q, set(qmap[q["id"]]["gold"]))
    control = {q["id"]: q for q in arms["control"]["questions"]}
    excluded = sorted(i for i, q in control.items() if q["invalid_all"])
    lines = []
    for arm in results["arms"]:
        qs = [q for q in arm["questions"] if q["id"] not in excluded]
        total_gold = sum(len(qmap[q["id"]]["gold"]) for q in qs)
        n_hits = sum(len(q["gold_hits"]) for q in qs)
        gold_score = {"recall_gold": n_hits / total_gold if total_gold else None}
        arm["gold_score"] = gold_score
        if arm["arm"] == "control":
            lines.append(f"control: recall {n_hits}/{total_gold}; excluded {excluded}")
            continue
        dead = [q["id"] for q in qs if q["invalid_all"]]
        counted = [q for q in qs if not q["invalid_all"]]
        sum_l = sum(len(control[q["id"]]["gold_hits"]) for q in counted)
        overlap = sum(len(set(q["gold_hits"]) & set(control[q["id"]]["gold_hits"])) for q in counted)
        carrier_misses = [{"q": q["id"], "id": c} for q in counted
                          for c in qmap[q["id"]]["carriers"]
                          if c in control[q["id"]]["gold_hits"] and c not in q["gold_hits"]]
        reasons = []
        if dead:
            reasons.append(f"no valid runs for {dead}")
        if carrier_misses:
            reasons.append(f"carrier missed {carrier_misses}")
        if sum_l and overlap * 100 < GOLD_RATIO_PCT * sum_l:
            reasons.append(f"overlap {overlap}/{sum_l} below {GOLD_RATIO_PCT}%")
        passed = None if sum_l == 0 and not dead else not reasons
        gold_score.update(overlap=overlap, librarian_hits=sum_l, ratio=overlap / sum_l if sum_l else None,
                          carrier_misses=carrier_misses, excluded=excluded, **{"pass": passed},
                          fail_reason="; ".join(reasons) if passed is False else None)
        lines.append(f"{arm['arm']}: overlap {overlap}/{sum_l}, recall {n_hits}/{total_gold}, pass {passed}"
                     + (f" ({gold_score['fail_reason']})" if passed is False else ""))
        lines += [f"  {arm['arm']} {q['id']} misses {q['gold_misses']}" for q in counted if q["gold_misses"]]
    results["gold_rule"] = GOLD_RULE
    return lines


def _write_atomic(path: str, data: dict) -> None:
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(os.path.abspath(path)), suffix=".tmp")
    with os.fdopen(fd, "w") as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
    os.replace(tmp, path)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("files", nargs="+", metavar="BASELINE RESULTS | RESULTS")
    parser.add_argument("--gold", metavar="QUESTIONS", help="score against QUESTIONS.json (gold mode) instead of a baseline")
    parser.add_argument("--write", action="store_true", help="store the scores back into RESULTS")
    args = parser.parse_intermixed_args(argv)
    if len(args.files) != (1 if args.gold else 2):
        parser.error("give BASELINE RESULTS, or --gold QUESTIONS RESULTS")
    results_path = args.files[-1]
    with open(args.gold or args.files[0]) as f:
        reference = json.load(f)
    with open(results_path) as f:
        results = json.load(f)
    for line in (score_gold if args.gold else score)(reference, results):
        print(line)
    if args.write:
        _write_atomic(results_path, results)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
