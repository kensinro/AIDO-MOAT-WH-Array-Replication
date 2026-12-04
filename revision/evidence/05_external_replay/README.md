# Historical opaque-input decision replay (R1.5 / R2.10)

Run in a disposable Linux environment with chroot privilege:
```sh
sudo python revision/evidence/05_external_replay/reproduce.py
```
The preserved CUT15 archive includes the historical adapter, replay worker, 90 archived derived feature/witness inputs, opaque-to-evaluation mapping, frozen predictions and historical evaluation flags. It contains no raw telemetry files. Archive SHA-256: 26ef292b55f1d1fffce6d5381e65c5f4e8a15efa7f4619d135e620a1314bc5eb. The worker receives only adapter and opaque features; evaluator mapping and flags are not copied into its chroot. UID 65534 and a host-file access probe are checked. The expected prediction hash is c17bc3d3e1d27d42cd85e429125358b0f6c28ddba4ec9d41404c99b42c126728.

Historical results: 90/90 candidate, state and topology matches (270 fields); 83 UNDERDETERMINED, 5 ABSTAIN, 2 EXACT_SOURCE_ENTITLED; historical evaluation flags give containment 55/90 and exact correctness 2/2. The public runner recomputes decisions and recounts archived evaluation flags; it does not independently rescore original Gold. Archived witness summaries were extracted for historical singleton families. Neither this replay nor the Python audit hook proves historical prospective Gold isolation or security against hostile native code. Raw telemetry regeneration and formal witness admission remain unverified. This is distinct from the development predicate reconstruction runner under revision/20261204/raw_replay, whose 270 formal witnesses are UNKNOWN and which does not recover the historical exact entitlements.
