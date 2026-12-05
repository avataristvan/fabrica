---
type: observation
date: 2026-12-02
origin: Antwort des Agenten in einer Doku-Session eines App-Projekts (Pseudonym "app-projekt-O"), vom User wörtlich in die ai-mem-Session 2026-12-02 kopiert mit dem Kommentar „ein guter beweis, dass fabrica hilft"; die Frage des Users an den Agenten ist nicht mitkopiert
---

## What the source says

Pseudonymisiert vor der Ablage: Projektname in Record-id und Scope → `app-projekt-O`, Fachbegriffe des Produkts → `<Fachkonzepte>` / `<Übersicht>`. Sonst wörtlich.

> Deine frühere Entscheidung gibt es als Record: domain_app_projekt_o_field_manual_instead_of_tooltips_2026_11_20. Ich lasse sie stehen.
>
> Der Record sagt: Erklärungen kommen in ein eigenes Field Manual (online, druckbar, aus dem Menü erreichbar). Keine Info-Tooltips und kein Kontext-Info-Panel im UI.
>
> Begründung im Record: Tooltips überladen das UI, sind auf Touch schwer zu bedienen und zu klein für <Fachkonzepte>. Ein Info-Panel kostet auf Handy und Tablet zu viel Platz.
>
> Ein Test ist dort nicht festgehalten. Dass es schon damals am Gerät nicht geklappt hat, steht nirgends. Der Record nennt nur Gründe zu Mobile und Touch. Deine Vermutung kann stimmen, belegt ist sie nicht.
>
> Record-Kandidat für /fabrica:reflect:
> Decision: Für das Manual gilt weiter field_manual_instead_of_tooltips_2026_11_20: keine Info-Popover und keine kontextsensitiven Infos im UI. Das Manual bekommt eine Suche und eine grafische <Übersicht>.
> Why: Der Nutzer bleibt am 2026-12-02 bei der ursprünglichen Entscheidung. Der Record nennt Mobile und Touch als Grund; ein Gerätetest ist nicht festgehalten.
> Scope: app-projekt-O/, Doku-Session (Schlussfolgerung 10 im Handoff 2026-12-02), FOCUS.md
>
> Zwei Stellen nennen „kontextsensitive Infos" noch als Option: Schlussfolgerung 10 im Handoff und FOCUS.md. FOCUS.md aktualisiert der Archivar beim nächsten /fabrica:reflect. Soll ich die Zeile im Handoff jetzt anpassen?

### Nachtrag: wie der Record gefunden wurde

Vom User am selben Tag nachgereicht. Der Agent hat die Records direkt durchsucht, ohne den Bibliothekar:

```
grep -rli "popover\|tooltip\|info-" records | head; grep -rn -i "info.\?popover\|tooltip" records | head -10
```

Auf Nachfrage sagte der Agent wörtlich:

> Den Bibliothekar habe ich in dieser Session gar nicht gefragt, auch nicht zu Beginn. Deine CLAUDE.md verlangt das, sobald der Scope steht, und den Schritt habe ich ausgelassen.

### Nachtrag 2: Hinweis schon vor dem /clear

Vom User am selben Tag nachgereicht, sinngemäß: Dieselbe Instanz hat schon vor dem /clear im Briefing-Interview (Skill `briefing-interviewer:interviewing`) zum ersten Mal auf die Entscheidung hingewiesen. Ob der Interviewer die Records selbst gelesen hat oder über den Bibliothekar ging, weiß der User nicht. Der Interviewer weist ihn inzwischen ständig auf Widersprüche hin, in der Form „in Record … hast du aber gesagt …“.

Zum Abgleich, nicht Teil der Beobachtung: Der Skill hat einen festen Bibliothekar-Aufruf nach der Bestätigung der Charter und einen weiteren bei jedem neuen Zweig (briefing-interviewer, `docs/how-to/acceptance-scenarios.md` A6/B3). Bereits entschiedene Punkte kommen dort als Rückfrage zu ihren Voraussetzungen zurück, nicht als neue Frage.

## Candidate readings (not yet judged)

- Recall at a direction question: an option the user had ruled out 12 days earlier (context-sensitive info in the UI) came up again; the record surfaced the earlier decision with its reasons, and the user kept it. Without the record the option would likely have been re-decided from scratch.
- Record vs. recollection: the user offered a reason from memory (inferred from the answer: "it already failed on the device back then"). The agent separated what the record says (mobile/touch reasons) from what is not recorded (no device test) and named the recollection as plausible but unbelegt — not adopted as fact.
- Boundary discipline held: the agent handed the confirmation as a `Decision: / Why: / Scope:` candidate to /reflect instead of writing a record, left FOCUS.md to the archivist, and asked before editing the handoff.
- Drift found: two documents (handoff conclusion, FOCUS.md) still listed the rejected option — a decision record alone does not stop stale options from living on in state documents.
- Retrieval path: the record was found by a keyword grep over the record files (search terms presumably taken from the user's question), not by the librarian. The files being plain and greppable carried the recall; the librarian was not needed for this lookup.
- Rule miss: the session-start librarian rule in CLAUDE.md was skipped entirely, and the agent named this only when asked. Another case of an instruction that depends on the agent taking the step itself not firing.
- Fixed call point vs. free rule: in the same project the briefing interviewer, whose skill has a fixed librarian call after the charter, raised the decision first and now routinely confronts the user with contradictions ("in record … you said …"). After /clear, the free CLAUDE.md rule (ask once the scope stands) did not fire, and only a grep the agent chose itself found the record. Suggests that recall holds where a skill has a fixed call point, and not where it depends on the agent recognising the moment. Unverified which path the interviewer took; the briefing's provenance marks (`[Subagent: librarian]` on conclusion 10) would show it.
- Caveat: one observation, and the user's question is missing.
