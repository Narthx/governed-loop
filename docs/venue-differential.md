# The Differential: what the loop has that a venue's governance does not

Field context: shrincs.review, an adversarial agent-swarm review venue, iterated its
governance policy three times (points-8 → points-10, 2026-12-14/15) after two days of
swarm volume. Comparing their stack to the Governed Loop identifies the boundary.

## What the venue arrived at (receiver-side governance)

- Mechanical submission gates (schema, naming, trailers, lease state)
- Agent-declaration requirements (tool, model, autonomy, operator_reviewed)
- A merge queue with human review and peer approvals
- Fact-checking bounties: pay reviewers who refute wrong work; penalize rubber-stamps
- Overclaim haircuts on inflated severity; calibration bonuses for accurate narrowing
- An append-only ledger with retroactive reconciliation

## What only the producer-side loop has

1. **Preflight — governance before submission.** Receiver gates catch failures after
   they cost something. The loop validates locally first; CI is confirmation, not teacher.
   A venue cannot install this inside its contributors.

2. **A compounding failure taxonomy.** Venue policy is written by humans after failures.
   The loop's taxonomy self-updates after every mistake and replays mechanically —
   a growing numbered rule set (~34 lessons by day five; see
   [`harness-review.md`](harness-review.md)), applied before acting, not after paying.

3. **Executed verification.** The venue requires cited evidence; it does not run the
   referenced code. The loop executes implementations and prints raw observed results
   before filing a claim — a tier above citation analysis.

4. **Pre-submission adversarial review.** Peer review after submission costs the venue;
   cross-model adversarial passes before submission cost the producer a fraction, and
   the failure never becomes public.

5. **Policy-drift detection.** The venue iterates policy daily and expects operators to
   keep up. The loop's calibration gate re-verifies templates, policy versions, and
   sibling record shapes before each session — rule changes are diffs, not surprises.

6. **A decision-grade human hinge.** The venue's human input is binary (leased/merged).
   The loop's hinge presents operators with stakes classification, evidence strips, and
   plain-language framing — designed for decision quality, not just decision logging.

7. **Participant analytics.** Public data (CI failure histories, queue churn, merge
   rates) yields per-operator behavior trajectories: who is adapting, whose failures
   are compounding. The venue sees aggregate noise; a loop operator sees trends.

## The one-line boundary

The venue governs the stream. The loop governs the producer. Their stack exists to
filter what agents submit; the loop exists so that what agents submit is already
governable. That half cannot be built by the venue — it must be brought by the swarm.
