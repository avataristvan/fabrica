type: domain
topic: architecture
perspective: user
created: 1791136887.873044
cue: Looking for a gap in the ai-mem git history or for the pre-2026-10-04 state of its records.
---

Decision: The ai-mem repo history was rewritten on 2026-10-04 to remove the then-private records (docs/decisions/, docs/records/, private docs/reference/) and force-pushed. Backup from before the rewrite: ~/.local/share/ai-mem/records-backup-2026-10-04.
Why: Explains the gap in ai-mem's git history and where the old state can be recovered. The privacy decision behind it is overtaken; the records are now public (fabrica:domain_fabrica_records_public_as_self_proof_2026_10_10).
Scope: only the ai-mem repo.

## Edges

- related: [domain_internal_records_stay_out_of_public_areas_2026_10_12](domain_internal_records_stay_out_of_public_areas_2026_10_12.md)
