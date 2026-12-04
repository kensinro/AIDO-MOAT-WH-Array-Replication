# ARRAY-D-26-06281 — Revised Replication Candidate (CUT25)

**Candidate identity:** ARRAY-MR-RC1 (2026-12-04)  
**Status:** reviewer-facing **candidate on a working branch**, not a tagged public release, not a Zenodo deposition, and not an author-approved submission.
**Baseline verified commit:** `2066effa400cc123b1f3eea5a10ef63c4f811cd4`. The candidate documentation commit may differ; pin the relevant commit before reproducing.

## Version and claim boundaries

| Layer | Identification | What it supports |
| --- | --- | --- |
| Historical public release | v0.2.1; Zenodo DOI `10.5281/zenodo.22884399` | Original published replication payload only; do not attribute the December MR extensions to this DOI. |
| Major-revision reference implementation | Working branch `mr/array-d-26-06281-cut20`; baseline commit above | Verified revised regression and preserved historical test interfaces; NOT complete identity with missing historical source. |
| Sequential extension | `revision/20261204/verified/CUT19.zip.b64` and `run.py` | Finite-step D1 passive / D2 single-axis IG default (adaptive optional) / D3 falsification; verification policy and entitlement gates. This is an extension, not a retroactive rewrite of historical outputs. |
| Earlier MR archives | `revision/20261203/*.zip` | Separate, individually identified experimental artifacts; NOT automatically integrated into the CUT19 runner or the original v0.2.1 distribution. |

## Reproduce the verified sequential packet

Run from the repository root, using Python 3.10+:

```bash
python revision/20261204/verified/run.py
python -m pytest revision/20261204/verified/test_verified_packet.py -q
```

The runner decodes `CUT19.zip.b64`, validates the decoded ZIP SHA-256, checks member SHA-256 entries, executes three unittest modules (11 unit tests in the prior verified run), and compares case-level CSV bytes. The fixed decoded archive SHA-256 is:

```
08d5adf36ba8ed582f488aa8e00641caa3fe5b3abf209de1aeeaca62a02f7e8c
```

The 14-member manifest and 20 canonical fixtures are specification/reference regression checks, NOT 20 independently observed external cases. The 432-condition integration matrix is overlapping implementation verification, not 432 external experiments. Historical v0.1 source is not recovered.

### Existing public reference checks (preserved)

```bash
python scripts/verify_array_v0_2_0.py
python scripts/recompute_p4_endpoints.py
```

Do not claim that this README itself proves fresh CI success. The previous passing CI records are GitHub Actions runs `47263659996` and `47263659994` at baseline commit. Verify new commits separately.

## Research-evidence register and availability limits

See `revision/20261203/manifest.json` for SHA-256 hashes of archived CUT02/CUT03/CUT04/CUT06/CUT07 ZIP files. These are present on the working branch, but each remains a separate packet, with its own claim boundary. The 2026-12-04 verified packet is encoded alongside this document, but not merged with those earlier ZIP contents into a new, independently validated all-in-one distribution.

- Synthetic D1/D2/D3 and verification-policy experiments are exploratory, model-conditional results. Never translate their incorrect-identification reductions into patient, production, or external diagnostic performance.
- RCAEval RE2-TT matched-size comparator: WH 55/90, BARO 63/90, MMBARO 62/90. No superiority claim for WH; original telemetry visibility/preprocessing not fully matched.
- External source entitlement: 2/90, both correct; 83 UNDERDETERMINED, five ABSTAIN, zero resolved topology cases. No general external exact-source inference claim.
- 90-case opaque normalized-input replay and 270/270 field consistency do not constitute raw-telemetry end-to-end regeneration. **Raw Telemetry Replay remains HOLD** pending the input archive.
- CUT16 loose files are historical unverified transmission drafts. The verified runner above supersedes them as the supported test entry point; historical Git commits are retained.
- No source-level release identity, full historical generator recovery, expanded observational validation, or raw telemetry input availability is implied.
- Probe budget: no more than two additional probes; D3 cannot bypass witness, evidence sufficiency, or scope certification. Human authorization, repair execution, and subsequent re-audit remain separate.

## Release gate

Before any public GitHub tag/Zenodo archive or manuscript claims: (1) confirm package file hashes and new CI; (2) close/qualify reviewer evidence per comment; (3) synchronize Main/SI/Response and DOCX exports; (4) bind final exact document and code hashes; (5) IVAA independent review; (6) PI HUMAN GATE.

**This candidate is not the final journal release.**

## CUT26 unified integrity entry point

Run `python revision/20261204/verify_rc1.py` from the repository root. It checks the exact inventory, byte counts, SHA-256 and ZIP CRCs of five December 3 archives, then invokes the verified sequential packet runner. The root pytest collection also includes this gate. Archive identity does not establish full experimental reruns. CUT25 CI run 47267859289 completed successfully; CUT26 requires its own CI result.
