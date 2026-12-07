# 04. Product strategy and MVP

## What "10x" means here
A buyer today spends hours a week across portals, WhatsApp and newspapers and still misses things. 10x better means: matches arrive within hours, each already verified open, with a checklist, in the channel they already use. Measure it: time to find one good opportunity, share of matches rated bid-worthy, bids submitted per month.

## Architecture (reusable core, minimal first)
1. **Source layer:** portals, MDA/state sites, notices, with monitors and change detection. Start with 10 to 20 sources, not 200.
2. **Verification layer:** is it open, is the deadline correct, is the buyer real, is the document reachable. Human spot-check queue. Store a verified timestamp.
3. **Classification and matching:** sector, location, size, requirements vs business profile. Start with rules plus an AI model call; keep the model behind an interface so vendors are swappable (model-independent orchestration).
4. **Delivery:** WhatsApp, email, simple web dashboard.
5. **Tenant isolation:** per-customer profile and data separation from day one; never mix customer data in prompts without isolation.
6. **Usage and spend controls:** per-customer model-call budget, daily cap, alert when cost per customer passes a threshold (cost control is the margin).
7. **Feedback loop:** "useful / not useful" on every match feeds ranking. This is the compounding asset.

## Smallest product that delivers a wow today
**Demo in under 5 minutes:** 6 questions (sector, location, size, capabilities, past contracts, contract range) then 5 verified matches with deadlines and requirements. Deliver by web and WhatsApp. Behind it, a human can verify the 5 matches manually for the first 50 demos. That is acceptable and fast ("do things that don't scale"), and it protects accuracy.

## Priority scoring (value, speed, differentiation, revenue; 1 to 5)
| Feature | V | S | D | R | Build order |
|---|---|---|---|---|---|
| Database audit and verification flags | 5 | 5 | 4 | 5 | 1 (before anything) |
| 6-question demo with 5 matches | 5 | 4 | 4 | 4 | 2 |
| WhatsApp/email delivery of matches | 5 | 4 | 3 | 5 | 3 |
| Requirement checklist per opportunity | 4 | 3 | 5 | 4 | 4 |
| Feedback buttons | 3 | 5 | 4 | 3 | 5 |
| Payments in naira (subscription link) | 4 | 4 | 2 | 5 | 6 |
| Customer dashboard | 3 | 2 | 2 | 3 | 7 |
| Outreach Engine automation | 2 | 2 | 1 | 2 | later |
| Mobile app, integrations, workflows | 2 | 1 | 2 | 3 | after 20 customers |

## Build gates
Gate 1 (H5): database audit at least 90% accurate. If not, fix data before building the demo.
Gate 2 (H2): 60% of demo matches rated bid-worthy by 10 prospects.
Gate 3 (H3): 5 prepaid pilots before building the dashboard.
