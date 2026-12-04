# Major revision evidence index — ARRAY-D-26-06281

Working integration branch, not a tagged release. Historical v0.2.1 and its DOI remain unchanged.

## Executable evidence

| Evidence | Entry point | Boundary |
|---|---|---|
| R1.2 scope certification | `python revision/evidence/02_scope_certification/reproduce.py` | 1,512 dependent synthetic fixtures, stipulated model applicability; not external validation |
| Sequential regression | `python revision/20261204/verified/run.py` | normalized-evidence conformance, not historical raw regeneration |
| Archive integrity | `python revision/20261204/verify_rc1.py` | five archived packets and sequential regression; not all experiments rerun |
| Development replay | `python revision/20261204/raw_replay/run.py` | archived predicate reconstruction, not raw telemetry regeneration or Gold scoring |

Existing packets: [20261203 manifest](../20261203/manifest.json).
The baseline RC1 commit is 5fe7314fc392b228829c1c1557c214e386976073.
## Additional evidence integrated

- [Historical case design](01_historical_protocols/README.md): `python revision/evidence/01_historical_protocols/recount_design.py` — reconstructs archived 372-case design inventory, not injection generation.
- [Paired RCA scoring](03_rca_comparators/README.md): `python revision/evidence/03_rca_comparators/recount.py` — author-derived scoring rows, not raw prediction regeneration.

- [Historical opaque replay](05_external_replay/README.md): `sudo python revision/evidence/05_external_replay/reproduce.py` — archived feature/witness decision-stage replay in Linux chroot, not raw regeneration or fresh Gold scoring.

Remaining evidence links and integrated CI are pending. No claim of complete public evidence coverage is made.

- [R1.3 signed interaction](06_signed_interaction/README.md): `python revision/evidence/06_signed_interaction/verify.py` — original synthetic source and four regenerated output hashes; matched generator, not independent validation.

- [R2.4 integration repair and complexity](07_r24_integration/README.md): deterministic repair replay and optional timing benchmark; not end-to-end WH performance.

- [Shared evidence and gate aggregate](08_shared_gate/README.md): synthetic replay and retrospective aggregate arithmetic only; no case-level gate regeneration.
