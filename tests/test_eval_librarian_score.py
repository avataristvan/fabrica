"""Gold mode of scripts/eval_librarian/score.py, and the unchanged baseline mode."""
import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
_SPEC = importlib.util.spec_from_file_location("eval_librarian_score", ROOT / "scripts" / "eval_librarian" / "score.py")
score = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(score)

GOLD10 = [f"g{i}" for i in range(10)]


def _runs(*cited, invalid=()):
    return [{"run": n + 1, "relied_on": list(c), **({"invalid": True} if n in invalid else {})} for n, c in enumerate(cited)]


def _questions(**per_q):
    return {"questions": [{"id": q, "gold": g, "carriers": c} for q, (g, c) in per_q.items()]}


def _results(**arms):
    return {"arms": [{"arm": a, "questions": [{"id": q, "runs": r} for q, r in qs.items()]} for a, qs in arms.items()]}


def _gold_score(results, arm):
    return next(a for a in results["arms"] if a["arm"] == arm)["gold_score"]


def _ten_vs(p_ids):
    qs = _questions(q1=(GOLD10, []))
    lib = [GOLD10] * 3
    res = _results(control={"q1": _runs(*lib)}, p={"q1": _runs(*([p_ids] * 3))})
    score.score_gold(qs, res)
    return _gold_score(res, "p")


def test_pass_at_exactly_80_percent():
    gs = _ten_vs(GOLD10[:8])
    assert gs["pass"] is True and gs["overlap"] == 8 and gs["librarian_hits"] == 10


def test_fail_at_79_percent():
    qs = _questions(q1=([f"g{i}" for i in range(100)], []))
    ids = [f"g{i}" for i in range(100)]
    res = _results(control={"q1": _runs(ids, ids, ids)}, p={"q1": _runs(ids[:79], ids[:79], ids[:79])})
    score.score_gold(qs, res)
    gs = _gold_score(res, "p")
    assert gs["pass"] is False and "below" in gs["fail_reason"]


def test_fail_on_carrier_miss_despite_full_ratio():
    qs = _questions(q1=(["a", "b"], ["a"]), q2=([f"h{i}" for i in range(20)], []))
    hi = [f"h{i}" for i in range(20)]
    res = _results(control={"q1": _runs(["a", "b"], ["a", "b"], ["a", "b"]), "q2": _runs(hi, hi, hi)},
                   p={"q1": _runs(["b"], ["b"], ["b"]), "q2": _runs(hi, hi, hi)})
    score.score_gold(qs, res)
    gs = _gold_score(res, "p")
    assert gs["ratio"] >= 0.8 and gs["pass"] is False
    assert gs["carrier_misses"] == [{"q": "q1", "id": "a"}]


def test_librarian_hits_zero_is_undefined():
    qs = _questions(q1=(["a"], ["a"]))
    res = _results(control={"q1": _runs([], [], [])}, p={"q1": _runs(["a"], ["a"], ["a"])})
    score.score_gold(qs, res)
    gs = _gold_score(res, "p")
    assert gs["pass"] is None and gs["ratio"] is None


def test_majority_with_one_invalid_run_needs_both_valid():
    qs = _questions(q1=(["a", "b"], []))
    res = _results(control={"q1": _runs(["a", "b"], ["a"], ["a", "b"], invalid=(1,))},
                   p={"q1": _runs(["a"], ["b"], ["a", "b"], invalid=(2,))})
    score.score_gold(qs, res)
    q = res["arms"][1]["questions"][0]
    assert q["valid_runs"] == 2 and q["gold_hits"] == [] and q["gold_misses"] == ["a", "b"]
    assert res["arms"][0]["questions"][0]["gold_hits"] == ["a", "b"]


def test_control_invalid_all_is_excluded_from_sums():
    qs = _questions(q1=(["a"], []), q2=(["b"], []))
    res = _results(control={"q1": _runs(["a"], ["a"], ["a"]), "q2": _runs([], [], [], invalid=(0, 1, 2))},
                   p={"q1": _runs(["a"], ["a"], ["a"]), "q2": _runs(["b"], ["b"], ["b"])})
    score.score_gold(qs, res)
    gs = _gold_score(res, "p")
    assert gs["excluded"] == ["q2"] and gs["librarian_hits"] == 1 and gs["pass"] is True
    assert res["arms"][0]["questions"][1]["invalid_all"] is True


def test_plain_path_invalid_all_fails_visibly():
    qs = _questions(q1=(["a"], []), q2=(["b"], []))
    res = _results(control={"q1": _runs(["a"], ["a"], ["a"]), "q2": _runs(["b"], ["b"], ["b"])},
                   p={"q1": _runs(["a"], ["a"], ["a"]), "q2": _runs([], [], [], invalid=(0, 1, 2))})
    score.score_gold(qs, res)
    gs = _gold_score(res, "p")
    assert gs["pass"] is False and "q2" in gs["fail_reason"]


def test_question_mismatch_raises():
    qs = _questions(q1=(["a"], []), q2=(["b"], []))
    res = _results(control={"q1": _runs(["a"])}, p={"q1": _runs(["a"])})
    with pytest.raises(SystemExit):
        score.score_gold(qs, res)


def test_gold_cli_writes_pinned_fields(tmp_path):
    qf, rf = tmp_path / "q.json", tmp_path / "r.json"
    qf.write_text(json.dumps(_questions(q1=(["a"], ["a"]))))
    rf.write_text(json.dumps(_results(control={"q1": _runs(["a"], ["a"], ["a"])}, p={"q1": _runs(["a"], ["a"], ["a"])})))
    assert score.main(["--gold", str(qf), str(rf), "--write"]) == 0
    out = json.loads(rf.read_text())
    assert out["gold_rule"] and out["arms"][1]["gold_score"]["pass"] is True
    assert "pass" not in out["arms"][0]["gold_score"]


BASELINE_OUTPUT = """edited: q1 1/3 FAIL | q2 1/3 FAIL | q3 2/3 pass
control: q1 2/3 pass | q2 3/3 pass | q3 3/3 pass
  edited q1 run 1: core 4/4, outside ['antipattern_ai_mem_path_via_mcp_env_misses_hooks']
  edited q1 run 3: core 4/4, outside ['domain_dream_after_every_reflect_2026_09_26']
  edited q2 run 1: core 7/5, outside ['arch_overview']
  edited q2 run 3: core 7/5, outside ['arch_overview', 'learning_e2e_file_backend_after_restart_2026_10_04']
  edited q3 run 3: core 3/2, outside ['todo_ai_mem_violates_link_type', 'todo_frontmatter_value_injection', 'todo_symlink_following_delete']
  control q1 run 2: core 2/4, outside []
"""


def test_baseline_flag_between_positionals(tmp_path):
    d = ROOT / "scripts" / "eval_librarian"
    results = tmp_path / "r.json"
    results.write_text((d / "post_edit_2026_10_11.json").read_text())
    assert score.main([str(d / "baseline_2026_10_10.json"), "--write", str(results)]) == 0
    assert "rule" in json.loads(results.read_text())


def test_baseline_mode_unchanged(capsys):
    d = ROOT / "scripts" / "eval_librarian"
    assert score.main([str(d / "baseline_2026_10_10.json"), str(d / "post_edit_2026_10_11.json")]) == 0
    assert capsys.readouterr().out == BASELINE_OUTPUT
