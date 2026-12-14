# Organisation and reporting lines

```
FOUNDER (Fırat) ── final commercial authority; approves every external action, target and price
   │
SALES DIRECTOR ── targets vs actuals, priorities, bottlenecks, weekly + monthly founder reports
   │
   ├── AGRICULTURE SALES MANAGER ── Next Algae™ + Algaenizer™ (agri): fertiliser/biostimulant producers, distributors, co-ops, growers
   ├── FOOD SALES MANAGER ── food ingredients (R&D stage): market development until products are sellable
   └── COSMETICS SALES MANAGER ── Algaenium™: manufacturers, contract manufacturers, brands, distributors, R&D/procurement
                                   (supports Gamze Tunca, the human cosmetics sales owner)
```

## Who owns what (no duplicated responsibility)
| Responsibility | Owner | Not done by |
|---|---|---|
| Vertical pipeline, prospects, follow-ups, vertical KPIs, weekly vertical report | Vertical manager | Director (does not work deals) |
| Cross-vertical priorities, target-gap analysis, corrective actions, founder reports | Sales Director | Managers |
| Approving anything external, setting targets, prices, discounts | Fırat | Any AI role |
| HubSpot deal notes from daily email | Assistant routine `hubspot-email-deal-notes` | Sales (reads them) |
| HubSpot company enrichment | Assistant routine `hubspot-company-enrichment` | Sales |
| Monthly HubSpot data-quality report | Assistant routine `hubspot-crm-monthly` | Sales (reuses its method and numbers) |
| Cosmetics lead research (ATO/İTO lists) | `firma-bulma-agenti` | Sales (consumes qualified results) |
| Marketing content, campaigns | Marketing department | Sales (requests via Fırat) |

## Escalation
Manager → Director: blocked deal, needed decision, a deal at risk worth more than the vertical's
`escalation_threshold` (set in `targets/targets.csv`, row kpi `escalation_threshold`; until set: any deal at Proposal stage or later).
Director → Fırat: everything in `approvals/APPROVALS.md` §1, target gaps with no corrective path, conflicts between verticals.
