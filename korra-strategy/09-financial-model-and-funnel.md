# 09. Financial model and the 1,000-customer funnel

> **Updated 7 Dec 2026:** team of 1, budget NGN 100,000, contracted = signed. Where this file assumes a team of 3, NGN 2.5m startup, or paid-only customers, file 11 (`11-solo-bootstrap-revision.md`) governs.

**Every input is an unverified hypothesis I chose so the tool could run.** None is a quote, a supplier price or customer data. Replace each with real figures. The tool prints a "$" sign; read all values as naira (NGN). Raw runs: `../founder/scen/*-cfo.md`.

## Inputs (same for all scenarios)
| Item | Value | Basis |
|---|---|---|
| Price per client-month | NGN 30,000 | Placeholder to test with real prospects |
| Variable cost per client-month | NGN 9,100 | AI compute 4,000, payment fees 600, messaging 1,500, onboarding/support 3,000 (all estimates) |
| Contribution per client-month | NGN 20,900 (70%) | Computed by the tool |
| Fixed monthly cost | NGN 2,800,000 | Team of 3 1,800,000; tools 400,000; marketing 600,000 (estimates) |
| Startup spend | NGN 2,500,000 | Demo and data work 1.2m; legal 0.4m; launch 0.9m (estimates) |
| Break-even | about 134 paying clients (2.8m / 20,900); the tool shows about 5 client-months a day | Computed |

## Scenarios (paying clients per month, December 2026 to November 2027)
| Scenario | Month 1 | Month 6 | Month 12 | Year 1 operating profit | Cash needed before it pays back | Startup earned back |
|---|---:|---:|---:|---:|---:|---|
| Conservative | 2 | 32 | 100 | about -NGN 23.2m | about NGN 25.7m | Not in year 1 |
| Base | 5 | 105 | 390 | about NGN 4.4m | about NGN 13.4m | Month 12 |
| Stretch | 10 | 400 | 1,200 (1,000 by month 10) | about NGN 100.4m | about NGN 7.8m | Month 6 |

Read this correctly: the conservative case loses money for the whole year; the base case needs about NGN 13.4m of cash before turning cumulative positive; the stretch case depends on growth nobody has demonstrated. The ramps are my assumptions, not forecasts.

## What-ifs (base case, from the tool)
| Change | Year 1 profit |
|---|---|
| Price down 10% | about -NGN 1.0m (turns negative) |
| Volume down 20% | about -NGN 3.2m (turns negative) |
| Unit costs up 15% | about NGN 2.0m |
The base case is fragile: a modest price cut or volume miss wipes out year-1 profit. Fixed costs (team) dominate, so keep the team small until 100 paying clients.

## Funnel to 1,000 contracted customers
Formula: messages = contracts / (reply rate x demo-completion rate x close rate).
| Conversion set | Reply | Demo done | Close | Messages needed | Per day over 24 days | Completed demos needed (per day) |
|---|---:|---:|---:|---:|---:|---:|
| Pessimistic | 2% | 30% | 10% | about 1.67m | about 69,000 | 10,000 (417) |
| Central | 5% | 40% | 15% | about 333,000 | about 13,900 | 6,667 (278) |
| Optimistic, warm/partner | 20% | 50% | 25% | about 40,000 | about 1,700 | 4,000 (167) |
Even the optimistic case needs 167 completed demos a day for 24 days, with no audience yet. Conclusion: 1,000 by 31 Dec 2026 is infeasible. Using the base scenario, 1,000 active clients arrives after month 12; the stretch scenario reaches it around month 10.

## Capacity and sales cycle
- Onboarding: a 48-hour onboarding promise with 1 customer-success person handles about 5 new clients a day (hypothesis); above that, templates and group onboarding are needed.
- Sales cycle: unknown. For a NGN 30,000 a month plan, I expect days, not months, but that is a guess; measure it in the first 10 deals.
- Acquisition cost: unknown. Break-even logic: with 20,900 monthly contribution, a client acquired for NGN 60,000 pays back in about 3 months if they stay.
- Churn: unknown; the model assumes none, which flatters every scenario. Add a churn input once you have 3 months of data.

## Disclaimers
Projections, not advice. An accountant should check structure, payroll, VAT and tax before money moves.
