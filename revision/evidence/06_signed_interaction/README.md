# R1.3 — controlled signed interaction comparator

From repository root: `python revision/evidence/06_signed_interaction/verify.py`.

The original author-controlled synthetic source is preserved byte-for-byte. The verifier regenerates four JSON outputs in a temporary directory and checks their archived SHA-256 hashes. To retain the detailed outputs, run `python revision/evidence/06_signed_interaction/run.py` separately.

Eight binary fault vectors, seven nonempty masks, 56 dependent conditions per comparator. Gold inclusion: 44/56, 48/56, 56/56; correct unique: 10, 15, 21; incorrect unique: 2, 2, 0 for unsigned, signed additive, interaction-aware respectively. The interaction-aware forward equation matches the stipulated generator. This is not a blind test, historical P3B coefficient recovery, WH execution, or evidence of universal superiority. A singleton is not an entitlement certificate. The empty fault set is included. Sensitivity varies interaction coefficients without recalibration. This does not close all of R1.3.
