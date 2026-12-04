# ARRAY Major Revision — Reviewer Reproduction Quick Start (candidate)

This working branch supports the major revision of *Evidence-Bounded Supervisory Diagnosis of Compositional Failures in Modular Software Systems* (ARRAY-D-26-06281). The **tested MR evidence snapshot** is `293902140e0ccfd7dad2d64e7078ed45f8fd0b2b`. This commit is an author-controlled revision candidate, **not** a formal MR release or archival DOI. The v0.2.1 material below describes the separate historical release.

## One-command MR evidence reproduction

Tested with GitHub Actions on Linux. Use Python 3.11 and Git:

```bash
git clone https://github.com/kensinro/AIDO-MOAT-WH-Array-Replication.git
cd AIDO-MOAT-WH-Array-Replication
git checkout 293902140e0ccfd7dad2d64e7078ed45f8fd0b2b
python reproduce_all.py
```

Expected portable result: **8 PASS + 1 SKIPPED**, with JSON output in `reproduction_report.json`. The historical opaque replay requires opt-in and Linux chroot privilege; the portable mode explicitly skips it rather than presenting an unrun test as passed. Failed tasks return a nonzero exit code.

Optional isolated reproduction, **only** in an appropriately privileged disposable Linux environment:

```bash
sudo python reproduce_all.py --include-isolated --report isolated_report.json
```

Expected result in the author-controlled isolated CI environment: **9/9 PASS**. Never run this privileged command on a production machine.

### Nine evidence modules

1. `historical_design` — historical design recount
2. `scope_certification` — bounded synthetic scope entitlement checks
3. `rca_scoring` — matched candidate-set RCA comparator recount
4. `archive_and_sequential_regression` — archived and bounded sequential checks
5. `development_predicate_reconstruction` — development predicate reconstruction (not historical opaque telemetry recovery)
6. `signed_interaction` — synthetic signed-interaction checks
7. `r24_integration_repair` — integration parity and repair checks
8. `shared_evidence_and_gate_aggregate` — shared-evidence negative results and aggregate witness gate checks
9. `historical_opaque_replay` — opt-in isolated replay; no full raw telemetry-to-historical prediction regeneration claim

### Verified author-controlled CI evidence

- [MR CI: portable and isolated jobs passed](https://github.com/kensinro/AIDO-MOAT-WH-Array-Replication/actions/runs/47341972775).
- [Original regression CI: six jobs passed](https://github.com/kensinro/AIDO-MOAT-WH-Array-Replication/actions/runs/47341972887).
- [Evidence at frozen tested commit](https://github.com/kensinro/AIDO-MOAT-WH-Array-Replication/tree/293902140e0ccfd7dad2d64e7078ed45f8fd0b2b/revision/evidence).

These CI outcomes represent **author-controlled automated reproduction**, not independently performed external replication. The results do **not** establish broad RCA superiority, matched raw telemetry visibility, production effectiveness, prospective historical Gold isolation, or complete historical generator recovery. In the N=90 matched candidate-set comparator WH had 55/90 Gold source containment, compared with BARO 63/90 and MMBARO 62/90; WH must not be described as superior on that metric. The historical opaque replay and development predicate reconstruction have distinct evidentiary scopes. Published historical release v0.2.1 and DOI `10.5281/zenodo.22884399` are preserved and must not be overwritten. Formal MR release, new DOI, and submission require PI authorization.

Windows/macOS MR reproduction and anonymous reviewer access have not yet been independently confirmed.

---

# AIDO-MOAT-WH — Array Replication Package V0.2.1

Public replication package for the manuscript:

**Evidence-Bounded Supervisory Diagnosis of Compositional Failures in Modular Software Systems**

This repository is a clean reviewer-facing release surface derived from the governed AIDO-MOAT-WH reproducibility lineage. It intentionally excludes internal project history, working notes, submission-management records, and unrelated implementation material.

## Quick start

Install the frozen baseline package and run the original Protocol 1–3 / R³ checks:

```bash
python -m pip install -e ".[test]"
python -m wh_reference reproduce --data-root data --output artifacts
pytest -q
```

Run the Array-specific governed checks:

```bash
python scripts/verify_array_v0_2_0.py
python scripts/recompute_p4_endpoints.py
```

## Protocol 4 expected recomputation

The second command recomputes the headline endpoints from the frozen case-level score table and checks them against the frozen confirmatory result:

- N = 90
- exact-source entitlement = 2/90
- selective correctness = 2/2, conditional on entitlement
- false exact-source entitlement = 0/90
- UNDERDETERMINED = 83/90
- ABSTAIN = 5/90
- case-level HOLD = 0/90
- topology = 90/90 TOPOLOGY_UNDERDETERMINED

## Specification reconstructibility

The governed reconstruction materials support:

- 20/20 canonical decision-edge cases
- 9,216/9,216 generated property checks
- 18/18 input-normalization checks
- exact regeneration of the frozen 64-case blind-prediction JSON
- 64/64 historical re-score across 14 load-bearing fields using the exact surviving V0.1 CPython-3.13 compiled adjudicator

The original historical V0.1 source `.py` file has not been recovered. The surviving compiled V0.1 executable bytecode is hash-bound and clean-executed. Complete historical implementation ↔ revised published-specification equivalence is not claimed.

## Claim boundary

This package supports result reproducibility and auditability. It does **not** establish:

- production effectiveness
- autonomous repair safety
- broad RCA coverage
- external personnel/institutional replication
- unrestricted reproducibility of the complete WH product implementation

## Release integrity

The public repository is an append-only clean release surface. The historical/private development repository is intentionally not exposed.

See:

- `MANIFEST_SHA256.json`
- `MANIFEST_SHA256_ARRAY_V0.2.1.json`
- `CODE_AVAILABILITY.md`
- `REPRODUCIBILITY.md`

## License

See `LICENSE`. Public availability does not by itself grant reuse rights beyond those stated in the license file.


## V0.2.1 release-identity repair

V0.2.1 binds the public replication release to the exact current Array submission artifacts without changing the scientific payload:

- Main V1.5 SHA-256: `9a59c6d735e70d759a9ec5997b1dd5124ecbf7054b48bc411472fe7d67551357`
- SI V1.5 SHA-256: `466d7f24aa1af36955e29f678e26b51c2e0a1fcefbcace139cdb548a75717724`
- Highlights V1.2 SHA-256: `48b43b9db9b17d0e502b34af5adfd5bffb56cb9e53b06220cd15e04a967f4e1b`

The previous Zenodo V0.2.0 DOI is `10.5281/zenodo.22879998`. Zenodo V0.2.1 version DOI: `10.5281/zenodo.22884399` (https://doi.org/10.5281/zenodo.22884399).
