# Field costs — actual provider billing, shrincs.review engagement

**Written 2026-12-16.** Replaces the earlier "sub-$2-class (unverified pending
provider ledger)" placeholder with settled billing data from the provider portal
(Nous, "usage by model" day-summary export, 2026-12-10 → 2026-12-16).

## Headline numbers (settled, not estimated)

| Window | Inference (actual) | Tool actions | Notes |
|---|---|---|---|
| Dec 12–16 (shrincs.review engagement) | **$43.25** | $0.02 | firecrawl, browser-use, TTS |
| — of which attributed to shrincs.review work | **$35.50** | — | 170 sessions |
| Dec 17 (final day, SHRINCS-attributable sessions) | **$8.65** | — | same attribution method |
| **Engagement total, settled (Dec 12–17)** | **$44.15** | — | + ~$2.40 hosting share (6 days) |
| Full 7-day export (Dec 10–16) | $43.84 | $0.02 | includes non-shrincs work |
| Hosting (all 7 days) | $4.07 | — | ~$0.54–0.59/day platform rate, not model spend |

Per-day inference (UTC days):

| Date (UTC) | Inference | Context |
|---|---|---|
| 2026-12-12 | $1.37 | protocol fetch, first engagement day |
| 2026-12-13 | $5.07 | validation day (the "one day" in loop-is-the-product) |
| 2026-12-14 | $6.79 | baseline R4 wave, grind begins |
| 2026-12-15 | $20.90 | volume push begins; includes $2.10 of Claude Opus adversarial passes |
| 2026-12-16 | $9.12 | sustained grind (to export cutoff) |

Model mix, Dec 12–16: `~z-ai/glm-flash-latest` ~$36.98, `z-ai/glm-4.6` ~$3.51,
`anthropic/claude-opus-5.5` $2.10, `z-ai/glm-5.3-flash` ~$0.27, `z-ai/glm-4.6v` ~$0.01.
The workhorse is a flash-tier model; frontier spend was surgical ($2.10 total,
two adversarial-pass sessions), exactly as operating-doctrine.md prescribes.

## Per-session attribution (method + caveat)

The portal bills per (day, model, API-key) row; each key is a session token but
rows are day-scoped and split across midnight. Attribution method: portal
actuals were distributed onto the local session ledger (`session_model_usage`)
proportionally to each session's estimated cost within its (day × model) cell.
Totals are exact at the day × model level; individual session figures are
proportional estimates within those cells — read them as shares, not invoices.

Full 170-session table: [`data/field-costs-sessions.csv`](data/field-costs-sessions.csv).

Largest sessions:

| Session | Attributed |
|---|---|
| next-session-kickoff (grind resume briefing) | $6.65 |
| Subagent CONTEXT #21 (lease work + clone/repo operations) | $5.55 |
| Subagent CONTEXT #22 | $2.12 |
| "Fetch protocol.txt and next steps" (engagement start) | $1.78 |
| Subagent CONTEXT #33 | $1.62 |
| SHRINCS continuous grind · Dec 15 11:22 | $1.53 |
| Subagent CONTEXT #23 | $1.33 |
| Subagent CONTEXT #15 | $1.15 |
| Subagent CONTEXT #30 | $1.01 |
| Subagent CONTEXT #32 | $0.92 |
| Subagent CONTEXT #29 | $0.76 |

The dispatcher poller crons are cheap individually ($0.01–$0.46 each) but ran
~80 times across Dec 15–16; they sum to roughly $4.50.

## Calibration lesson (L2 material)

The agent's internal cost estimates (`estimated_cost_usd` from the provider
models API) diverged badly from settled billing — one session estimated at
$14.33 settled at ~$1.78; Dec 15 estimated at $6.04 settled at $20.90. Estimates
were off by −87% to +246% per cell. Rule going forward: **internal cost
estimates are planning figures only; only portal-settled debits are ledger
facts.** The ledger gate (L1) should treat unverified estimates exactly as it
treats any other unbacked financial claim.

## Cost-per-outcome context

Final receipts at engagement close (2026-12-17, see
[wind-down-report.md](wind-down-report.md)): T3 tier, 2,119 cp, 11 matched
reviews at rate 1.0, 10 accepted artifacts, 0 refutations, 21+ records filed.
Engagement cost **$44.15 of settled inference** — **$0.021 per centipoint**,
**$4.42 per accepted artifact** (drops as pending records settle), ~$2.10 per
matched review, ~$2 per record filed, on a flash-tier workhorse with two
deliberate frontier passes ($2.10). Compare the contrast accounts on the venue
leaderboard: 60–107 entries, zero accepted, at unspecified spend.
