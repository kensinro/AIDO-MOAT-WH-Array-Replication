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
Additional comparator, historical design and opaque replay evidence is pending inspection and integration. No claim of complete public evidence coverage is made.
