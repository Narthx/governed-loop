# Prior art and positioning

**Written 2026-12-16; engagement-close figures added 2026-12-17.** Where the Governed Loop stands relative to what the
field already ships, so an evaluator can spend attention on the differences
instead of rediscovering the overlap.

## What is already standard (adopt, don't rebuild)

The surrounding shell of this architecture is now 2026 orthodoxy. A harness
adopter should use existing machinery for it:

- **Policy-as-code gates on agent actions.** Open Policy Agent / Cedar
  evaluating tool calls before execution, rules versioned in git and tested in
  CI; codified in OWASP's DevSecOps guidance ("least agency," agent
  registration, named approval owner). This is the natural implementation
  substrate for this loop's L1.
- **Human approval gates / autonomy ladders.** Published by most platforms and
  consultancies (e.g. five-level autonomy models; task-type × autonomy
  matrices; permission modes in coding agents). Equivalent in spirit to the
  human hinge — but framed as "human approves the PR," not as a doctrine.
- **Immutable audit logs and permission boundaries.** Standard enterprise
  agent-security fare, sold as product by several vendors.
- **Academic governance stacks.** Layered Governance Architecture (sandboxing,
  intent verification, zero-trust inter-agent auth, audit logging), the CASE
  framework, TRIAD. Same general shape as L0–L6, arrived at independently.

If an evaluator's takeaway is "governance layer around the orchestrator with
gates and a human hinge," that is table stakes, and this repo claims no
originality for it.

**Note on the reference implementation:** the standard shell in this system was
built from scratch rather than on OPA or a platform — deliberately, as a design
validation, not as a recommendation. Independent convergence (arriving at the
same architecture the field standardized, independently of the field's standard
approaches) is evidence the pattern is load-bearing. It is also why the recommendation above is to
*adopt* the standard layer and spend engineering effort only on the
differentiating parts (§ below): the author has built both and priced the
trade.

## What is not standard (the differentiation)

1. **Producer-side failure taxonomy as compounding capital (L2).** Existing
   guardrails frameworks assume the rules are written by architects (policy
   files, threat models, control matrices). Here the rules are *mined from the
   agent's own failures, same-day, real events only, numbered, and promoted
   into mechanical gates when machine-detectable.* The economic claim — cost
   per failure class is paid once, competitors re-pay theirs indefinitely — is
   not part of any mainstream framework.
2. **Adversarial convergence as the submission criterion (L3).** The field's
   merge criterion is human approval. Here it is: a fix pass followed by a
   clean adversarial pass, with heterogeneous reviewer lineages, and the human
   reserved for irreversible acts. A different autonomy boundary than anything
   shipped, and the one that produced the field record (11-for-11 matched
   reviews at zero refutations, engagement closed 2026-12-17).
3. **The ledger as settled-outcome reputation (L4).** Policy engines log
   decisions for compliance; this ledger records settled *outcomes* and makes
   the receipt itself the reputation. No mainstream analogue.
4. **Executed verification (L1b).** Claims checked by running the referenced
   code against canonical sources at pinned hashes, not by reading prose —
   stated as a testable invariant ("no claim leaves without a check that would
   have caught its negation").
5. **Autonomy expansion mechanics (spec §7).** The bounded-autonomy amendment:
   autonomy grows by widening the class of pre-verified, bounded-blast-radius
   work; removing a gate is itself an irreversible act. Most published ladders
   describe *levels*; this specifies the *mechanism and its audit trail*.

## One-line positioning

The market has converged on guarding the agent from outside (policy engines,
approval gates, audit logs). This loop's contribution is making the agent stop
failing from inside — the taxonomy, the convergence criterion, and the
expansion mechanics — layered on top of, not instead of, the standard shell.

*Field-cost receipts for the claims above: [`field-costs.md`](field-costs.md).
The scoreboard behind the convergence claim: the venue's public ledger,
summarized in the README.*
