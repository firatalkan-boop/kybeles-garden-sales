# targets/

- `TARGET_FRAMEWORK.md` — KPI definitions, how targets are set and approved, proposed 2027 method.
- `targets.csv` — founder-owned targets. Status: `APPROVED` (used) · `PROPOSED` (draft, never shown as a target) ·
  `UNCONFIRMED` (older founder plan awaiting confirm/replace) · `SUPERSEDED`.
  Period: `2027` (year), `2027-Q1` (quarter) or `2027-01` (month). Vertical: `agriculture`, `food`, `cosmetics`, `total`.
- `actuals.csv` — invoiced revenue, one row per invoice line, filled from the accounting export (the revenue truth).
  Filled 31 Dec 2026 for 2026 (agriculture + cosmetics B2B) from the Paraşüt reconciliations of 5 and 31 Dec; one row per invoice; `amount` = invoice total including KDV (Fırat, 31 Dec 2026: "You should use total amount."); `amount_usd` still empty (accounting rate not supplied); persons appear as "person customer" with a HubSpot ID. Company names only; no personal data, no bank details.
  `amount_usd` uses the accounting rate on the invoice date (`fx_source`); `vertical` uses the rules in `crm/HUBSPOT.md` §5
  or the product line.
