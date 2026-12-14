# ⚠ FICTIONAL — sample customer journey: "Fictional Agri Producer A"

Shows how one customer moves through the 13 steps, who acts, where it is recorded, and where Fırat must approve.
Everything below is invented.

| # | Step | Who | What happens | Recorded in | Founder approval |
|---|---|---|---|---|---|
| 1 | Market research | Agriculture Manager | Country database shows Producer A makes organomineral fertiliser and lists microbial products (VERIFIED: company website, date) | `verticals/agriculture/intel.md` | — |
| 2 | Identify | Agriculture Manager | Company exists in HubSpot (enriched by the assistant) | HubSpot company | — |
| 3 | Qualify | Agriculture Manager | Fit ✓ (makes biostimulants), reach ✓ (R&D manager known), market ✓, evidence ✓ → deal created, stage *Lead – qualified* | HubSpot deal | — (after live authorisation; before that the manager lists it for a human to create) |
| 4 | Outreach plan | Agriculture Manager | Draft intro email + TDS for AlgaTrio | `approvals/queue.csv` SAL-E-0xx | **Yes** — email is external |
| 5 | Meeting | Fırat / team | Technical call held; need: raw material for a new seaweed+microbe product | HubSpot note → stage *Discovery* | — |
| 6 | Presentation | Team | TDS/COA sent | HubSpot note | (documents already approved) |
| 7 | Sample | Team | 5 L AlgaTrio within the standing sample rule, sent 20 Jan; follow-up task 3 Feb | HubSpot stage *Sample sent* + sample date + task | Within the standing rule; beyond it → **Yes** |
| 8 | Trial | Customer | Lab and pot trial; result date set | HubSpot stage *Trial / PoC* | — |
| 9 | Quotation | Agriculture Manager drafts, Director checks | Price recommendation with volume logic | `approvals/queue.csv` SAL-Q-901 | **Yes** — price and offer |
| 10 | Negotiation | Fırat | Customer asks for a 5 % discount | HubSpot note; new approval for the discount | **Yes** — discount |
| 11 | Order | Fırat accepts | Deal *Closed Won*; invoice FICT-003 in `actuals.csv` | HubSpot + invoices | **Yes** — accepting the order |
| 12 | Delivery & satisfaction | Agriculture Manager | Delivery check task; satisfaction call note | HubSpot tasks/notes | — |
| 13 | Repeat | Agriculture Manager | Reorder reminder 6–8 weeks before last year's order date; new deal "reorder", Deal type Existing | HubSpot | Offer → **Yes** |

**How the Director sees it:** the deal appears in the dashboard's "Important opportunities" while at Proposal, its invoice
counts toward the agriculture revenue target, and as an existing customer the reorder counts as repeat revenue.
If the offer had stalled > 10 days, the daily run would list it as an overdue next action and the weekly report would
name it in the corrective-action table.
