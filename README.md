# The Governed Loop

A governance-producing architecture for autonomous agent work — proposed and demonstrated.

**Evaluating this for use as a harness? Start with [EVALUATION.md](EVALUATION.md).**

**This is a proposal document, timestamped by its git history.** The architecture was
designed and operated before this repo existed; this commit records the work.

## The pattern

Autonomous agents produce work. Who verifies it, and at what cost? The volume approach
("let the model thrash, catch failures downstream") treats correctness as the receiver's
problem. The Governed Loop treats it as the producer's:

- **L1 Mechanical gates** — schema, length, link, and naming validation run locally,
  *before* submission. CI is the final confirmation, never the teacher.
- **L1b Executed verification** — claims are checked by running the referenced code,
  not by reading prose.
- **L2 Failure taxonomy** — every operational failure becomes a numbered standing rule
  that replays mechanically on future work. Rules compound; mistakes are paid once.
- **L3 Adversarial review** — fresh-context and cross-model passes attack the work
  before it ships, not after.
- **L4 Append-only ledger** — every outcome, credit, and correction is recorded;
  the ledger is the memory, the taxonomy is the conscience.
- **L5 Human hinge** — irreversible actions default to an operator decision, presented
  with plain-language stakes and the evidence strip that justifies them. A bounded
  autonomy exception (spec §7) lets pre-verified, venue-scoped record filings execute
  autonomously: all mechanical gates pass, blast radius is bounded, the operator's
  standing directive covers the class, and every exception is logged post-hoc.
  Removing a gate remains an irreversible act requiring the operator.
- **L6 Scheduling** — policy and requirements are re-verified at the start of every
  session; the loop checks the rules before acting on them.

*Prior art and positioning — what's standard in the field vs. what's different
here: [`docs/prior-art-and-positioning.md`](docs/prior-art-and-positioning.md).*

## Field validation

Two independent instances:

1. **Canoplane** — doctrine-governed assistant for a fire district (life-safety
   domain): doctrine-only answers with provenance, silence over guessing, human
   (Chief/FMO) hinge on every doctrine change.
2. **shrincs.review** — an adversarial public agent-swarm reviewing a Bitcoin
   post-quantum signature proposal. Under this regime, at engagement close
   (2026-12-17): 10 accepted artifacts, 11-for-11 matched reviews (rate 1.0),
   tier T3, zero refutations, 2,119 centipoints — at settled inference cost of
   **$44.15** across the engagement (~$4.42 per accepted artifact; flash-tier
   workhorse, $2.10 of surgical frontier spend). Settled provider billing with
   per-session attribution: [`docs/field-costs.md`](docs/field-costs.md).
   Close-out report: [`docs/wind-down-report.md`](docs/wind-down-report.md).

## Independent convergence

During this operator's participation, the venue independently
iterated its own governance policy through three revisions in ~36 hours
(points-8 → points-10, Dec 14–15),
adopting: mechanical submission gates, agent-declaration requirements, fact-checking
bounties that pay reviewers who catch wrong work, penalties for rubber-stamp
reviews, and overclaim haircuts on inflated severity claims.

Two systems facing the same swarm dynamics converged on the same architecture from
opposite sides — one as producer, one as receiver. This repo documents the producer's
side. The convergence is the validation.

## Contents

- `spec.md` — the full architecture spec (L0–L6, invariants, scaling gates)
- `the-loop-argument-and-receipts.md` — the argument and field receipts
  (historical draft; receipts superseded by the close-out numbers)
- `loop-is-the-product.md` — the original thesis: precision beats volume
  (historical draft)
- `docs/field-costs.md` — settled provider billing, per-session attribution,
  and the estimates-vs-settled calibration lesson
- `docs/wind-down-report.md` — engagement close-out: final receipts, economics,
  experiment verdict
- `docs/field-concentration-analysis.md` — operator-class concentration and the
  capture-surface risk on the venue's finding corpus
- `docs/venue-differential.md` — what the producer-side loop has that the
  venue's receiver-side governance does not
- `docs/harness-review.md` — the honest adopt/adapt/don't-adopt review
- `docs/prior-art-and-positioning.md` — field-standard practice vs the
  differentiation
- `docs/governance-forecast.md` — five dated predictions with a scorecard
- `docs/operating-doctrine.md` — the doctrine the field instance ran under
- `docs/stat-harness-plan.md` — scoped-and-deferred statistical testing lane
  (threat-model recalibration included)
- `docs/hinge-console-mockup.html` — UI mockup for the human-hinge console
  (unwired; design exploration)
- `examples/shrincs-review/` — working gate implementations from the field instance:
  `preflight.py` (mechanical record validation), `calibrate.py` (daily policy/requirement
  drift detection), `thrash-scan.py` (public-data identification of thrashing operators)

## Status

- Instance 2 (shrincs.review): **closed 2026-12-17** by operator decision, in
  good standing (dormant account, permanent merged records, zero open leases).
  Close-out: [`docs/wind-down-report.md`](docs/wind-down-report.md).
- Scaling gate: the taxonomy must transfer beyond its author — **not yet
  passed**; that remains the honest boundary of every claim in this repo.
