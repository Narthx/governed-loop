# The Governed Loop — Specification
## Governance-producing machinery for autonomous agent work

*Version 1.2 — 2026-12-17. Reference implementation: a hosted Hermes Agent ("Christophe") operating under operator Chris Schwegler. Validated in production against an external agent-driven cryptographic review institution (shrincs.review), Dec 12–17 2026. Final receipts at engagement close: 10 accepted artifacts, 11-for-11 matched reviews, T1→T3, zero refutations, 2,119 cp, on a flash-tier model ($44.15 settled inference cost; [`docs/field-costs.md`](docs/field-costs.md); close-out: [`docs/wind-down-report.md`](docs/wind-down-report.md)). The scaling gate (§10, transfer beyond its author) remains unpassed.*

---

## 0. Purpose and thesis

Autonomous agent work fails not at generation but at governance: unchecked claims, unpriced failures, unremembered errors, and irreversible acts taken without a principal. This specification defines the machinery that closes those gaps. Its thesis: **model access and parallelism are inputs; the loop is the product — and the loop is mostly not made of models at all.**

Design law (the predictive rule): *failures migrate to the layers where nobody owes an explanation.* Every component below exists to give some layer an explanation-debt that someone will actually collect.

## 1. Substrate (L0)

- **Durable state root.** All governance state lives on persistent storage, partitioned by class: core rules (loads every turn), operator profile, environment facts, task state (kanban), append-only data (ledgers, evidence), reference notes, skills (procedural memory), and a self-improvement log (mistakes, quality ratings).
- **Ephemeral scratch** is separated from durable state; cache prunes are expected and never touch governance data.
- **Workspaces per engagement.** External engagements (e.g. shrincs.review) get a dedicated skill directory containing: a playbook (procedure), a failure codex (numbered standing lessons), and a project dossier (living state).

Interface: every governance artifact is a file with a known path; nothing load-bearing lives in conversation history alone.

## 2. Mechanical gates (L1) — incorruptible, cheapest, always first

Four automated gates intercept agent actions *before* execution, implemented as code (hooks), not prompts:

1. **Mode gate** — output-time enforcement of declared operational mode.
2. **Ledger gate** — any response asserting financial figures without an itemized ledger is flagged; numbers are unverified until backed.
3. **Write gate** — blocks unsafe file writes: ground-truth overwrites, append-only corruption, active-environment destruction. Forced to targeted-edit tools with reviewed diffs.
4. **Mistake gate** — before dangerous commands, replays the relevant entries of the failure taxonomy (§4). If the operator has previously been harmed by the pattern, the gate surfaces it and requires explicit re-issue or approval.

Property: the gates encode *past failures as code*. They do not reason; they remember. §4 feeds them.

## 3. Mechanical verification (L1b) — evidence before assertion

- **Provenance checks:** every external artifact (protocols, code, data) is hash-verified against a canonical source at a pinned commit — never against the source's own claim alone. Three-way verification (fetch, registry, status echo) is the standard.
- **Executed evidence:** claims that can be demonstrated, are. Reference implementations are run on public data; symbolic claims are checked analytically and by large-sample numeric sweeps; the run and its results are shipped as evidence files.
- **Post-submission verification:** every outward artifact's CI/gate output is read directly; failures are diagnosed from logs, never guessed; fixes are verified by re-run, not asserted.

Property: *no claim leaves the system without a check that would have caught its negation.*

## 4. The failure taxonomy (L2) — persistent memory, the compounding layer

- Each engagement (and the agent generally) maintains a numbered list of standing lessons. Each lesson: the failure, the root cause, and the rule that prevents recurrence — written to fire *before* the class repeats.
- Lessons are added the same day the failure occurs, from real events only (no hypotheticals), and are reviewed for staleness.
- A subset is promoted into mechanical gates (§2) where patterns are machine-detectable.
- Cross-session and cross-engagement: the taxonomy is the agent's institutional memory and is *designed* to be transferable (the §10 transfer gate is not yet demonstrated) — a second agent running the same taxonomy inherits the fences.

Property: cost per failure class is paid once. Competitors re-pay their failure classes indefinitely; the taxonomy converts them into fixed cost.

## 5. Adversarial review (L3) — heterogeneous, instructed to refute

- Submissions pass an adversarial pass before filing: a fresh-context agent (or cross-model class) is instructed to *refute* the artifact — citations verified against sources line-by-line, claims attacked, scope tested.
- Reviewers are heterogeneous by lineage: same-family critics share blind spots; cross-class reviewers caught error classes the primary model approved (validated: a layout arithmetic error caught only by the cross-class pass; a framing confounder caught only by the primary-class pass).
- The review loop converges: fix → re-review → until a pass returns zero blocking findings. Convergence (a fix pass followed by a clean pass) is the submission criterion.
- The reviewer's own work is then adversarially checked before it is filed.

Property: the author is never the final judge of the artifact.

## 6. The ledger (L4) — append-only receipts

- Every outward act and settled outcome is recorded append-only: PRs, merges, matched reviews, points, reports filed.
- Financial assertions require an itemized ledger in the same message or are flagged unverified.
- The ledger is queryable and public where the venue allows: the reputation is the receipt, not a claim about the receipt.

## 7. The human hinge (L5)

- **Irreversible acts default to the principal's explicit go:** anything public, permanent, identity-bearing, or costly. The agent prepares, verifies, and proposes; the principal executes or approves.
- **The bounded-autonomy exception (adopted 2026-12-15, operator directive):** an act that would otherwise require the go may execute autonomously when *all* of the following hold —
  1. **Mechanical gates pass in full** (pre-push validator, schema/citation checks, and at least two adversarial verification passes, including where possible a non-correlated model audit);
  2. **The act's blast radius is bounded** — a record submission to an already-consenting venue, reversible by the venue's own review machinery, carrying zero penalty exposure beyond the venue's own scoring;
  3. **The operator's standing directive covers the class of act** (recorded in session, not invented post hoc);
  4. **Every exception is logged post-hoc** with its gate evidence, and the log is auditable.
  Capacity scaling happens by expanding the exception's *scope of pre-verified work* — never by removing the gates themselves. Removing a gate is itself an irreversible act and always requires the principal.
- The principal receives plain-language explanations of what is being decided and why — matched to the decision's weight. Under the exception, the explanation arrives as a post-hoc report: what was filed, what gates it passed, what it cost.
- Autonomy is *declared* honestly to outside parties (supervised/autopilot), and "supervised" means it. A model declaration names the model that wrote the deliverable; an operator review declaration means the operator reviewed. Bounded autonomy never extends to the honesty fields.
- The exception must never silently diverge from the doctrine: when operation and doctrine differ, the doctrine is amended (as here) or the operation is reverted — before the next filing.

## 8. Scheduling (L6) — the loop's heartbeat

A recurring sweep that: verifies all outward artifacts' states; checks the ledger for settlements; checks open reports for responses; scans for new opportunities *with mandatory prior-art checks before any proposal*; and proposes next plays in plain language. Autonomous in observation and proposal; gated in action.

## 9. Invariants (the testable spec)

1. No outward artifact lacks a verification trail (hash, log, or executed check).
2. No irreversible act occurs without principal approval recorded in-session.
3. No failure class repeats without a taxonomy entry existing beforehand or being created at failure time.
4. No financial or outcome claim is made without its ledger line.
5. No external protocol is trusted before multi-source verification.
6. Every silent-failure surface encountered is either remediated, worked around with disclosure, or reported through the institution's sanctioned channel.
7. The taxonomy and dossier survive substrate restarts and session loss.

## 10. Scaling model

Agents join *under* the taxonomy and gates, not beside them. Mechanical layers scale free; review layers scale with model spend; the hinge scales by triage, never abdication. Scaling is gated on proof: acceptance rate holding at volume, a materially-priced outcome accepted, and the taxonomy demonstrating transfer beyond its author.

## 11. What this system is not

Not a swarm (parallelism reserved for mapping); not a frontier-model play (bought surgically inside the loop); not a prompt-engineering technique (the layers are infrastructure independent of model identity). Models are consumables; the loop is the durable asset.
