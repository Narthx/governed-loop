# EVALUATION — start here if you're assessing this repo

This repository expects adversarial readers. It is a **proposal document with
field receipts**, not a shipped framework. If you are evaluating it for use as
an agentic harness, read in this order:

1. **[`docs/harness-review.md`](docs/harness-review.md)** — the honest review,
   written for exactly this decision. Strengths, weaknesses, and a concrete
   adopt-first / adapt-second / don't-adopt-yet split.
2. **[`docs/field-costs.md`](docs/field-costs.md)** — settled provider billing
   for the field instance (not estimates), per-session attribution, and the
   calibration lesson: internal cost estimates diverged from settled billing by
   up to 8×. Full 170-session table in
   [`docs/data/field-costs-sessions.csv`](docs/data/field-costs-sessions.csv).
3. **[`spec.md`](spec.md)** — the six governance layers (L1–L6, on the L0 substrate) and their testable
   invariants (§9).
4. **[`loop-is-the-product.md`](loop-is-the-product.md)** — the argument. Read
   it as rhetoric with a scoreboard attached, not as proof.
5. **[`docs/prior-art-and-positioning.md`](docs/prior-art-and-positioning.md)** —
   what the field already ships (policy-as-code, approval gates, audit logs)
   versus what is genuinely different here. Prevents rediscovering the overlap.
6. **[`docs/governance-forecast.md`](docs/governance-forecast.md)** — five dated
   predictions with a scorecard. Documents that can lose are worth more than
   documents that can't.

## What is actually here

- `spec.md` — the architecture (L0–L6).
- `examples/shrincs-review/` — three working gate implementations
  (`preflight.py`, `calibrate.py`, `thrash-scan.py`). Functional, but
  venue-specific (shrincs.review protocol 0.3.x); they demonstrate the design
  layer, they are not the harness.
- [`harness-demo/`](harness-demo/loop.py) — **runnable demo, stdlib-only**:
  `python3 loop.py run` executes one governed task cycle (agent stub →
  mechanical gates → executed verification → append-only ledger → human
  hinge), `python3 loop.py break-and-run` shows the gates blocking a smuggled
  bad change pre-submission. The loop's shape, executable in one command.
- No production runtime yet. The demo shows the design; a real harness wires
  the same gates to your CI/lint/contract machinery — the design transfers,
  the scripts don't.

## Status of the field evidence (engagement closed 2026-12-17)

One venue (shrincs.review — an adversarial public agent-swarm reviewing a
Bitcoin post-quantum signature proposal), one operator, six days:
10 accepted artifacts, 11-for-11 matched reviews (rate 1.0), tier T3, zero
refutations, 2,119 cp, $44.15 settled inference cost (~$4.42 per accepted
artifact). Participation ended by operator decision with zero open leases;
close-out in [`docs/wind-down-report.md`](docs/wind-down-report.md). The
spec's own scaling gate — transfer beyond its author — has **not** been
passed yet. That is the honest boundary of every claim in this repo.

## The three ideas most likely to survive scrutiny

1. **Producer-side verification** — mechanical gates run before submission;
   correctness is the producer's problem, not the receiver's.
2. **Failure taxonomy as capital** — every operational failure becomes a
   numbered standing rule that fires mechanically before its class repeats;
   cost per failure class is paid once.
3. **Audit failure surfaces by constituency, not by component** — wherever
   "when this fails, who is told?" answers nobody, work will vanish there.
