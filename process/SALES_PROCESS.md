# Common sales process (all verticals)

## 1. The 13 steps and where each lives
| # | Step | Where it is recorded | Canonical stage |
|---|---|---|---|
| 1 | Market research and opportunity identification | `verticals/<v>/intel.md` | — (before a deal) |
| 2 | Potential customer identification | HubSpot company (enrichment by assistant) + shortlist in `verticals/<v>/intel.md` | — |
| 3 | Customer qualification (§3) | HubSpot deal created when qualified | `lead_qualified` |
| 4 | Contact and outreach planning | HubSpot deal: next action + date; draft in `approvals/queue.csv` | `lead_qualified` |
| 5 | Meeting and communication management | HubSpot meetings/calls/emails/notes | `discovery` |
| 6 | Product presentation (TDS/COA, technical call) | HubSpot note + documents sent | `discovery` |
| 7 | Sample request and follow-up | HubSpot stage + `Sample sent date` | `sample_sent` |
| 8 | Trial / evaluation (field trial, lab/formulation trial, PoC) | HubSpot stage + trial dates/result | `trial` |
| 9 | Quotation preparation (founder-approved) | HubSpot quote or deal amount + approval id | `proposal` |
| 10 | Commercial negotiation | HubSpot notes; any price change = approval | `proposal` |
| 11 | Order acquisition (founder accepts the order) | HubSpot Closed Won + invoice in `targets/actuals.csv` | `won` |
| 12 | Order and delivery follow-up; customer satisfaction | HubSpot tasks on the won deal / company | `won` (post-sale) |
| 13 | Repeat sales and account development | New deal per order, Deal type = Existing business | `won` (repeat) |

Lost at any step → `lost` with a lost reason. Paused by the customer → `on_hold` with a review date (a task in HubSpot).

## 2. Canonical stages, probabilities and exit criteria
Aligned with Option A of the December 2026 CRM report (`kybeles-garden-assistant/hubspot/reports/2026-12_CRM_performance_report.md` §7),
so the HubSpot stage *ids* stay the same and only labels change if Fırat adopts it. Mapping: `process/stage_map.csv`.

| Canonical stage | Probability | Exit criterion (move on only when true) |
|---|---:|---|
| `lead_qualified` | 5 % | Real company, a named contact in HubSpot, need plausible (qualification §3 passed) |
| `discovery` | 10 % | Need known (crop/area, formulation, application); documents sent; next step agreed |
| `sample_sent` | 20 % | Sample shipped, with date; follow-up task set (≤ 14 days agri, ≤ 21 days cosmetics) |
| `trial` | 35 % | Trial/PoC started with a plan and an expected result date |
| `proposal` | 60 % | Written, founder-approved offer with amount and expected close date |
| `won` | 100 % | Founder accepted the order; invoice will follow |
| `lost` | 0 % | Lost reason filled |
| `on_hold` | (excluded from weighted pipeline) | Review date set |

## 3. Qualification (step 3) — a deal is created only if all are true
1. **Fit:** the company's business uses the product category (agri: makes or sells fertiliser/biostimulant/inputs or
   grows at scale; cosmetics: formulates or sells actives — see firma-bulma-agenti Rubric V2; food: formulates food/beverage/supplement).
2. **Reach:** a real decision route (R&D, procurement, owner) is identifiable.
3. **Commercial reality:** market we can ship to, plausible volume, no known blocker (registration, sanctions).
4. **Evidence:** at least one VERIFIED source for fit.
Fail → stays a company in HubSpot (no deal) or is logged in `verticals/<v>/intel.md` as "not qualified, reason".

## 4. Required fields per stage (target state; enforced after Fırat approves the HubSpot changes)
| From stage | Required |
|---|---|
| any open | owner, vertical, next action, next action date |
| `sample_sent` | sample sent date, product(s) |
| `trial` | trial start, expected result date |
| `proposal` | amount, currency, expected close date, approval id of the offer |
| `won` | amount, close date, deal type (new / existing) |
| `lost` | lost reason (picklist) |

## 5. Lost reasons (picklist)
no response · price · timing / season · chose competitor · no fit · product / registration · trial negative · duplicate · other (explain)

## 6. "Nothing disappears" rule
Every open deal has a next action date. A deal with no activity for 30 days is flagged stale; 60 days → the manager must
move it forward, put it `on_hold` with a review date, or close it as lost with a reason.
