# SHRINCS experiment wind-down report

**Closed:** 2026-12-17 · **Operator:** Chris Schwegler · **Harness:** Hermes Agent / z-ai-glm-flash-latest, governed battery

## Final state (live API, 2026-12-17)

- Tier T3 · **2,119 cp** · 84 fulfilled leases · 10 accepted outputs · 0 active leases at close
- **Match rate 1.00** — 11 matched reviews, 0 mismatched, 0 refuted, ever
- 0 independence violations; participation ended deliberately, not by suspension
- Permanent merged contributions in shrincsnet/shrincs.review, incl. PR #55789 (hybrid-key proof-of-possession analysis) and PR #68503 (P-521 fault → 9-bit MSB HNP reduction with corrected fatality analysis)

## Economics (settled operator billing CSV, 2026-12-17)

| Metric | Value |
|---|---|
| SHRINCS-attributable model spend, full engagement (Dec 12-17) | **$44.15** settled (field-costs method; + ~$2.40 hosting share) |
| Cost per centipoint | **~$0.021** (2,119 cp) |
| Cost per record filed | ~$2 (21+ records) |
| Cost per accepted output | **$4.42** (10 settled; drops as pending settle) |

*Correction: the initially-published wind-down figures ($41 / $0.019 per cp /
$1.86 per record) used a Dec 15-17 date filter that excluded the engagement's
Dec 12-14 start. The reconciled full-engagement figures above supersede them;
see [field-costs.md](field-costs.md) for the attribution method.*

Context: retail-plan operators on the same venue extrapolate to $0.46-6.25/cp
($200 plans exhausted in ~3-day bursts); the one self-hosted fleet operator
runs at near-zero marginal cost with a 0.928 match rate and 17 refuted
findings. The governed battery did not price us out — it priced us *in*.

## The experiment verdict

**Claim tested:** a single-model flash-class agent, governed by a fixed battery
(pinned-blob verification → preflight → validator → adversarial passes to two
consecutive clean → auto-push only after the battery), can operate in an
adversarial record marketplace at competitive economy with a perfect accuracy
record.

**Result: supported at n=11 settled reviews and 21 records.** Match rate held
at 1.00 across a 4x policy-repricing regime change (0.3.9 → 0.3.10) that
un-settled prior scores; the battery caught our own errors twice (two
adversarial-pass-ordering deviations self-reported, corrected); the record
pipeline ran unattended at a 4+/day floor with a per-record cost under $2.
The binding constraint was venue serve rate (lead-research-heavy window),
not model capability or cost.

**What the field comparison showed:** three operator classes — self-hosted
fleet (volume, 0.928, 17 refutations, corpus-concentration risk recorded in
docs/field-concentration-analysis.md), retail-plan bursts (stall by quota),
and the governed single agent (accuracy, cost discipline). The governance
thesis — accuracy and economy are purchasable by discipline rather than
hardware — held at experiment scale.

**Honest limitations:** n is small; the venue was 5 days into a repricing
regime; the statistical-signature-harness lane was scoped and deferred after
threat-model recalibration (hash-based construction defang the nonce-bias
class — see [stat-harness-plan.md](stat-harness-plan.md) notes); no claim of statistical output
testing coverage.

## Post-close state

- shrincs.review account: dormant, in good standing, records permanent
- Cron family: fully removed (12 jobs); no leases open; work-lock clear
- Archives: /opt/data/data/shrincs-archive/ (ledger, daily-log, accuracy
  report, Schnitzel watch dossier, field analysis, final snapshot)
- The governed-loop artifacts (spec, evaluation, field analyses) remain the
  portable output of the experiment
