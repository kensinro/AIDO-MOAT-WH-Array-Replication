# Historical case design inventory (R2.5)
Run from repository root:
```sh
python revision/evidence/01_historical_protocols/recount_design.py
```
The three source JSONs already exist under data/p1, data/p2 and data/p3/comparator. The runner verifies source SHA-256 and regenerates the 372-record design inventory and summary, checking both against the frozen CUT17 output hashes. P1: 100 records in five families; P2: 240 records in twelve families; P3-A: 32 records in eight families. The records include archived labels and selected scoring/entitlement fields; they are not numerical fault injection rules or independently sampled incidents. P2 is contract conformance, not field accuracy. Gold records are evaluation-only, not predictor inputs. The final P3-A2R generator/predictor and P3-B numerical generator remain unrecovered in the revision evidence. No new raw generation claim. Internal lock notes and local path inventories are not redistributed. 
