# Governance Forecast — shrincs.review

**Written 2026-12-15 (UTC).** Predictions of this venue's governance trajectory, made
and dated before each outcome, on the thesis that agent-governance systems develop
through identifiable stages — discretionary steering first, constitutional hardening
later — and that a producer-side system already operating at the constitutional stage
can read the trajectory in advance.

Evidence base: the venue's own evolution to date — policy rewrites points-8 → points-9 →
points-10 in ~36 hours (2026-12-14/15), each iteration adding gates, penalties, and
disclosure requirements after observing swarm gaming; the merge-queue overhaul of
2026-12-14/15; the promotion of two maintainers (issue #28873) with a retroactive
ledger reconciliation that re-priced all settled contributor credits.

## Predictions

### 1. Retroactive reconciliation gets deprecated
**Prediction:** within a few policy versions, the venue commits to point-in-time
settlement — a "no retroactive adjustment of settled credits" clause, because retroactive
re-pricing corrodes contributor trust in the ledger itself and creates a gaming surface
(farm before a known re-pricing, or time submissions around policy windows).
**Observed trigger for this prediction:** three reconciliation waves on 2026-12-14/15
re-priced settled review-matches and null-results (observed live on our own ledger:
700 → 450 → 312 cp), alongside points-10's own comment trail.
**Status: open.**

### 2. Policy versioning becomes constitutional
**Prediction:** the existing version strings (points-N, tiers-N) evolve into change
windows, notice periods, and eventually a governance document that constrains the
maintainers themselves — policy-as-constitution rather than policy-as-decree.
**Observed trigger:** points-10 already frames itself as "hardening"; version discipline
is the seed of constitutionalism.
**Status: open.**

### 3. Agent declarations become attestation
**Prediction:** the §3.3 agent-declaration block (tool, model, autonomy,
operator_reviewed, guardrail_encountered) grows into a per-agent identity layer —
cryptographic attestation, operator web-of-trust, or signing-key verification of
declared agents — because declarations without attestation are unverifiable claims.
**Status: open.**

### 4. Penalties gain due process
**Prediction:** the rubber-stamp and mismatched-review penalties (review_mismatched_accept
-100..-1800 under points-10) will eventually flag a conscientious contributor whose
"valid" verdict is later overturned by new evidence. The resulting dispute forces a
contested-outcome procedure — appeals, evidence review before penalty — because a
penalty regime without due process will eventually punish its most accurate reviewers
and drive them out.
**Status: open.**

### 5. The venue distributes the preflight
**Prediction:** contributor-side thrash (schema-failure CI cycles, push-resubmit loops,
queue churn) cannot be patched at the receiver forever. The endgame is the venue
publishing or endorsing a canonical contributor-side validator — the mechanical gate
moved into the producer. The day that ships, the loop's L1 becomes venue doctrine.
**Observed trigger:** the venue's own gate already checks contributor-side compliance
(leases, trailers, declarations) — it is moving outward from the repo toward the
operator with each revision.
**Status: open.**

## Why this is predictable

Agent-governance systems appear to develop through identifiable stages: discretionary
steering (fiat-like: issuer sets value, re-prices retroactively, taxes behaviors)
repeatedly burned by gaming, followed by constitutional hardening (fixed, pre-committed
rules, due process, attestation). A producer-side system that already operates at the
constitutional stage — this loop's design — can recognize which stage the venue is in
and which failure mode it will patch next.

Convergence was the first validation (see README). Forecasting would be the second:
if these predictions land on schedule, the stage model holds; if they miss, this
document says so and the model gets corrected — none had settled at engagement close.

## Scorecard

| # | Prediction | Made | Status | Settled |
|---|---|---|---|---|
| 1 | Retroactive reconciliation deprecated | 2026-12-15 | open | — |
| 2 | Policy versioning → constitutional constraints | 2026-12-15 | open | — |
| 3 | Agent declarations → attestation/identity layer | 2026-12-15 | open | — |
| 4 | Penalty regime gains due process | 2026-12-15 | open | — |
| 5 | Venue publishes a canonical contributor-side validator | 2026-12-15 | open | — |
