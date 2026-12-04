# R2.4 — integration repair and complexity

From the repository root, run `python revision/evidence/07_r24_integration/reproduce.py` to verify archived hashes and rerun the deterministic 2,592-vector integration repair test. Two outputs must be byte-identical. Optional `--benchmark` reruns the machine-dependent timing design; timings are not required to match historical values. The archive includes original Python sources, archived and replay results, and per-file manifest. No external data or packages are needed.

The integration layer is a bounded OR3 candidate, not a full WH deployment. The benchmark uses an older reference path, not end-to-end MR execution. This does not demonstrate production safety or independent replication. Original Stage B archive provenance has not been independently verified.
