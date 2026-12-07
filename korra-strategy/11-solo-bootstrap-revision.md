# 11. Revision: one founder, NGN 100,000, "contracted" means signed

This file supersedes the team, budget and "contracted" assumptions in files 00, 08 and 09. Facts received 7 Dec 2026: team of 1; budget NGN 100,000 (I assume total and one-time, not per month; correct me if not); database size not yet defined; "contracted" means a normal signed agreement.

## What this changes
1. **Money is the tightest constraint, not ideas.** NGN 100,000 pays for tools and data, not people. Everything that needs a developer, a designer or paid ads is out. Use no-code and manual steps.
2. **Your time is the real capacity limit.** Hand-selling cannot get near 1,000.
3. **The database must be measured before it is promised.** "Not defined yet" means step one is counting it, not selling it.

## Budget allocation (estimates, NGN 100,000 total)
| Item | NGN | Note |
|---|---:|---|
| Domain, hosting, basic tools | 12,000 | One-page landing page and demo form |
| AI/API credits for matching and summaries | 25,000 | Budget per customer; cap per day |
| Data and airtime for outreach and calls | 15,000 | |
| Payment link setup and test | 0 | Setup is normally free; fees come out of each payment (verify) |
| Business-name registration or legal template | 0 to 20,000 | Check actual cost; may need to be paid before a payment account opens |
| Reserve | 28,000 to 48,000 | About 1.5 to 2.5 months of fixed costs with no revenue |
Fixed running cost: about NGN 20,000 a month (tools 8,000, AI baseline 7,000, data 5,000). Startup spend about NGN 30,000. With no revenue the money lasts about 3 to 3.5 months. You need your first paid pilots by about mid-January.
Free tools to use: Google Sheets for the database view, WhatsApp Business, a free design tool, a payment link from a local payment provider.

## Two counts, always reported together
- **Contracted** = signed agreement (this can include a free, time-limited pilot).
- **Paying** = money received.
Rule: every free pilot must name its end date and the price it converts to, so "contracted" does not hide free users. Report both numbers every week.

## Revised December targets (solo)
| Metric | By 31 Dec |
|---|---|
| Database counted and 200-record audit done | 10 Dec |
| Segment chosen | 11 Dec |
| Demo profiles completed (manual or no-code) | 100 |
| Discovery conversations | 20 |
| Contracted (signed) pilots | 10 |
| Paying | 3 |
| Cash spent | no more than NGN 30,000 |
Why 10 signed: at 2 demos a day for 24 days you do about 48 demos. At a 15% to 25% sign rate that is 7 to 12 signed.

## Scenarios re-run for one founder (CFO tool; inputs are hypotheses)
| Scenario (paying clients) | Month 1 | Month 6 | Month 12 | Year 1 operating profit | Cash needed before turning positive | Startup earned back |
|---|---:|---:|---:|---:|---:|---|
| Solo conservative | 0 | 7 | 26 | about NGN 2.9m | about NGN 50,000 | Month 4 |
| Solo base | 1 | 22 | 100 | about NGN 10.9m | about NGN 30,000 | Month 2 |
| Solo with partners/referrals | 2 | 64 | 350 | about NGN 36.1m | about NGN 30,000 | Month 1 |
Raw runs: `../founder/scen/solo-*-cfo.md`. The tool prints "$"; read it as naira.

**Read these as flattering.** They assume: price NGN 30,000 a month is accepted; no churn; you are unpaid; no tax or VAT; no spend on your own living costs; and that paying clients reach those numbers at all. The conservative case needs NGN 50,000 of your NGN 100,000 before cash turns positive, which is half your budget; a two-month slip in the first paying client uses most of the rest. Plan for the cash to run out by mid-January if no one has paid.

## Why hand-selling cannot reach the big numbers
At 2 demos a day and a 15% close rate you sign about 0.3 clients a day, roughly 9 a month. To get beyond about 10 a month, customers must come from channels that multiply you:
- referrals (file 05, channel 4),
- associations and member demo days (channel 5),
- resellers such as accountants and registration consultants (channel 6),
- sharing links in each digest (channel 8),
- a free weekly digest that builds an audience (channel 9).
Drop channel 10 (enterprise sales) and channel 11 (automated outbound) until you have 20 paying clients. Use the AI engine as your team: let it do the research legwork (monitoring, summarising, drafting matches) while you do only calls and demos.

## 1,000 contracted customers
Not by 31 December 2026, even with "contracted" meaning signed. 24 days at your capacity gives about 7 to 12. It also isn't a good target for solo hand-selling. The partner-led scenario reaches about 350 paying by November 2027; 1,000 would need a distribution partner who brings hundreds of businesses at once (for example an association or a bank's SME desk). Treat that as the goal to engineer in 2027, and build the first partner conversations in December.

## Define the database first (new step 0)
You said the size isn't defined. Do this before anything else:
1. Export the database to CSV (one row per opportunity or buyer).
2. Run the profiler from the repo root:
   `python3 -I korra-strategy/tools/db_profile.py YOUR_EXPORT.csv --today 2026-12-07 --sample 200 --out db_report.md`
3. It reports: record count, duplicates, blank share per column, deepest sectors and states, how many are still open, how many have a source link, and writes `audit_sample.csv` with 200 random records for you to check by hand.
4. Fill the Y/N column. Pass rate of 90% or more means you can promise accuracy.
Keep the export out of Git (it is commercial data). Share it in this session instead and I will run the profile and rank the segments for you.

## Next 72 hours (solo)
1. Export the database and run the profiler (step 0). Send me the report or the file.
2. Spend 2 days on the 200-record audit. That is the whole project until it passes.
3. Pick one segment from the profiler's "deepest" tables plus who you can actually reach.
4. List 40 named people you can reach by phone or WhatsApp; no scraping.
5. Draft the signed-pilot agreement: one page, the end date, the price it converts to, the 30-day guarantee.

## Questions only you can answer
1. Is NGN 100,000 total, or per month? Is any of it already spent?
2. How many months can you live without income from this?
3. Do you have a registered business name (CAC) yet? It affects payment accounts and larger buyers.
4. How many businesses could you phone this week who already know you?
