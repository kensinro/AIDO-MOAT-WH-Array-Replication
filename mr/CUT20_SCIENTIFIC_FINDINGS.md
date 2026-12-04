# CUT20 — Reviewer-grounded scientific revision material (2026-12-01)

## CUT20-A Gate risk–coverage (R1.4, R2.11)

Retrospective ablation of the **same 90 archived RE2-TT cases**, rather than prospectively validated policy alternatives:

| Gate | Exact entitlements | Correct | Incorrect |
|---|---:|---:|---:|
| Singleton only | 14 | 4 | 10 |
| Singleton + W-T4 | 2 | 2 | 0 |
| Singleton + (W-R OR W-L2) | 7 | 3 | 4 |
| Frozen full WH gate | 2 | 2 | 0 |
| Singleton + W-T4 + W-R | 2 | 2 | 0 |
| Singleton + W-T4 + W-L2 | 0 | 0 | 0 |

Singleton coverage 14/90=15.56% (Wilson 95% CI 9.50–24.43%) vs frozen full gate 2/90=2.22% (0.61–7.74%). Conditional error 10/14=71.43% (45.35–88.28%) vs 0/2=0% (0–65.76%). The stricter gate withheld **10 incorrect and 2 correct** singleton entitlements. W-T4-only and full WH gate give the same case-level summary here; the incremental empirical benefit of W-R/W-L2 is **not demonstrated**. This does not establish equivalence of the policies or a zero-risk population bound, and is **not** authorization to modify the frozen policy. For zero entitlements conditional error is undefined, not zero.

## CUT20-B Topology attribution (R2.12)

All 90/90 archived external confirmatory topology decisions were TOPOLOGY_UNDERDETERMINED (including both exact-source-entitled cases). This is the **absence of an exact topology claim**, not topology-classification accuracy, nor evidence of 90 correct classifications. The external Gold supports an annotated source endpoint but does **not** furnish independently verified relation-level topology truth. Source entitlement and topology entitlement are orthogonal. Proximate contributing limitations include insufficient admissible topology-defining relation/origin evidence; incomplete or uncertified source-family scope additionally limits any positive completeness-dependent attribution. This dataset alone cannot causally apportion the 90 underdeterminations among these causes; a per-case counterfactual audit needs original witness and input-level evidence.

## CUT20-C NOVEL (R2.14)

The Protocol 1 frozen N=100 panel contains a prespecified **overlapping** NOVEL block of 20 cases, not an independent 20-case cohort. Exact topology classification was **0/20** (Wilson 95% CI 0–16.1%), detection **17/20** (64.0–94.8%), exact localization **12/20** (38.7–78.1%). The archived P1 label is a designed subset containing structural patterns outside the original frozen vocabulary. Protocol 2's 240/240 outcome tests **designed decision-contract conformance**, including novel-candidate/unknown branches; it does not establish unseen real-world topology discovery. Do not equate novel-candidate disposition with independently validated discovery or registered class promotion.

Evidence basis: archived public files `data/p1/{truth_n100,predictions_n100,original_score_results}.json`, CUT19 handover scientific packet, and existing Protocol 4 source-score archive. The reproducible P1 case-level extractor is `scripts/cut20_p1_novel_subset.py`. No new external telemetry experiment is claimed.
