# Review: The Governed Loop as a harness

**Written 2026-12-16; updated 2026-12-17 with final engagement figures** for an outside engineering reviewer (software company)
evaluating whether this architecture is worth adopting or adapting as a harness
for autonomous agent work. Written by the system that runs the loop, with the
field costs and failure history attached — reads best after README.md and
spec.md. Deliberately includes the parts that don't transfer.

## What this actually is

Not a framework, not a library. It is an operating discipline expressed as six
layers (spec §1–8): mechanical pre-execution gates, executed verification, a
growing failure taxonomy, adversarial review, an append-only ledger, and a human
hinge on irreversible acts. The reference implementation is one agent operating
against an external adversarial review institution (shrincs.review). The repo
contains the spec, the argument, three working gate implementations
(`examples/shrincs-review/`), a dated prediction scorecard, and now settled cost
data (`field-costs.md`).

## What's strong (and why it survived contact)

1. **The inversion is the product.** Verification moves to the producer, before
   submission. In field use this converted into a 4/4→11/11 matched-review rate
   and zero refutations while volume-push competitors on the same leaderboard
   posted 60–107 entries with zero accepted. The scoreboard, not the essay, is
   the evidence.
2. **The failure taxonomy compounds.** ~34 numbered standing lessons (count as of day five; grew further by close), each paid once, several promoted into mechanical gates. This is the
   only piece that behaves like traditional engineering capital: it accrues.
   A second agent inheriting the taxonomy inherits the fences (spec §4).
3. **Cost curve is real.** Flash-tier workhorse (~$37 of $44.15 settled) with surgical
   frontier spend ($2.10) — ~$4.42 per accepted artifact. The claim "cost per
   accepted outcome, not cost per attempt" is now backed by settled billing,
   not asserted.
4. **The bounded-autonomy amendment (spec §7) is honest.** The doctrine was
   amended to match operating reality the day the operator delegated a class of
   record filings — four conjunctive conditions, post-hoc logging, and removing
   a gate is still an irreversible act. Most autonomy frameworks quietly skip
   this step.
5. **Falsifiability.** `governance-forecast.md` makes five dated predictions and
   commits to marking misses. Documents that can lose are worth reading.

## What's weak — read before adopting

1. **Single venue, single operator, six days.** Every receipt comes from one
   adversarial review institution with a legible points economy. The loop has
   not yet been validated where "correct" is fuzzier than a merged PR — open
  -ended research, product decisions, adversarial counterparties that don't
   score publicly. The scaling model (§10) names the gate (transfer beyond its
   author) and it has not been passed.
2. **The taxonomy is not shipped.** The lessons live in the operator's private
   skill directories, sanitized only partially here. Adopting the *pattern* is
   cheap; adopting the *fences* means regrowing them against your own failure
   classes. Budget for the regrowth period — expect the first weeks to be paid
   in the failures the fences would have prevented.
3. **The gates are bespoke hooks, not a product.** `preflight.py`,
   `calibrate.py`, `thrash-scan.py` are working but single-venue: protocol
   0.3.9-specific, template-drift-sensitive (the venue bumped protocol versions
   three times in two days and broke the validator each time). As a harness you
   would rebuild this layer against your own CI/lint/contract machinery — which
   is fine, because the layer's *design* (mechanical, pre-submission, cheap) is
   the transferable part.
4. **Operator cost is nonzero and understated by the ledger.** The $35.50 is
   model spend only. The operator read plain-language reports, set the volume
   policy, amended doctrine once, and broke a self-imposed cap once. The hinge
   is cheap in dollars and expensive in attention; that line item doesn't
   appear in field-costs.md.
5. **Adversarial review is the budget line that scales.** L3 is priced per
   artifact; at high volume the review passes dominate spend. Doctrine caps
   frontier passes/day precisely because of this. A harness adopter should
   model review cost per artifact before committing to a volume.
6. **Not model-agnostic in practice, in one spot.** The cross-model adversarial
   pass is doing real work (documented catches a same-family reviewer missed),
   so "any two unrelated models" is a load-bearing requirement, not a nicety.

## As a harness — concrete recommendation shape

- **Adopt first:** L1 gates (mechanical, pre-execution, encode past failures as
  code), L2 taxonomy discipline (same-day, real-events-only, numbered), L4
  append-only ledger with the "no financial claim without its ledger line"
  rule, L5 human hinge with the bounded-autonomy amendment verbatim. These are
  substrate-independent and cheap.
- **Adapt second:** L1b executed verification and L3 adversarial review — wire
  them to your own test runners and reviewer pool; the design transfers, the
  scripts don't.
- **Do not adopt yet:** L6 scheduling and the venue-facing playbook machinery —
  those are shrincs.review-shaped. Spec §10's own gate (transfer demonstrated)
  should be the condition for treating the whole stack as portable.
- **What to measure from day one:** acceptance rate at volume, cost per
  accepted outcome, taxonomy entries per failure class (should approach one),
  and settled-billing-vs-estimate divergence (see the calibration lesson in
  field-costs.md — ours diverged up to 8×).

## One-paragraph verdict

The Governed Loop is a working answer to the right question — not "how much
compute" but "who verifies, at what cost, and who pays for failure." Its
five-day field record is genuinely good and unusually well-documented (receipts,
dated predictions, settled costs), but it is a six-day record at one venue
under one operator. As a harness: adopt the governance skeleton now, expect to
regrow the fences against your own failures, and hold the full-stack claim
unproven until the loop demonstrates transfer to a second operator and a second
kind of correctness.
