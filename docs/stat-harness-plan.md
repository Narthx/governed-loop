# SHRINCS statistical signature-output harness — queued lane

**Queued:** 2026-12-17 (operator go). **Goal:** the one check the whole venue lacks —
statistical testing of signature outputs against the pinned implementation.
Catches the class no static review can: biased randomizers, RNG decay, optimization
divergence, digest-derivation structure, key-derivation substructure, deliberate PRF
weakening (the dual-EC pattern).

## Phase 1 — Randomizer + digest distribution
- Pin impl/shrincs.py at current PIN-R4-impl-gsr commit; recompute blob SHA.
- Generate N=10^6 signatures in-process, fixed key, random messages; collect R, digest,
  signature bytes. Slice across sessions to respect the 2GB box (10k-signature chunks,
  append to npz/csv under /opt/data/shrincs/stat-harness/data/).
- Tests: per-bit chi-square on R (128 bits); Hamming-weight distribution of digests;
  R autocorrelation across the signing sequence; R-vs-message and R-vs-key mutual
  information; repeated-R collision scan; uniformity of the 81 IGNORED digest bits
  (the bits nobody audits); binomial CI on every test.

## Phase 2 — Cross-implementation differential
- Reference impl vs any optimized path (and the GSR verifier expectations) over 10^4-10^5
  RANDOM inputs; byte-compare. KATs only cover fixed vectors — this is the gap.

## Phase 3 — Keypair structure
- Thousands of keypairs: x-coordinate distribution, P-521/secp256k1 hybrid-half
  relationships (craftable-key structure), LiftX rejection rate vs theory.

## Phase 4 — File the results
- Clean run: null-result record (executed evidence class: harness + runner logs) —
  "no detectable bias at N=10^6 under tests X,Y,Z". This record establishes precedence.
- Any divergence: ordinary finding with the statistical evidence as receipts.
- Battery unchanged: preflight, validate_draft, adversarial passes BEFORE push.

## Rules
- All execution in isolated runners or pure-Python stdlib+numpy on our box; never run
  contributor code outside the pinned blobs (F2).
- Every claim must be reproducible from the harness file + pinned blob.
- Runner tags: stat-harness (own lane, no dispatcher lease needed).


## Threat-model recalibration (2026-12-17, why this lane was deferred)

The plan above was written importing the ECDSA nonce-bias threat model. On
review it does not transfer to this construction: SHRINCS is hash-based
(HMAC-SHA256 / SHA-256 foundations), so the randomizer R has no algebraic
link to the secret key — biased nonces do not yield key recovery the way
they do in ECDSA. The statistical-harness class is therefore a quality /
precedence lane (implementation divergence, index bias, first executed-
evidence record), not a critical security check. The scheme's real risks —
spec divergence and spec-level weaknesses (the dual-EC pattern) — live in
spec/proof re-derivation territory, which is the lead-research lane's job.
Deferred to after the economics checkpoint; see the operator discussion of
2026-12-17.
