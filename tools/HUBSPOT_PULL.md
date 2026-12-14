# Read-only HubSpot pull → snapshot

Run at the start of every daily / weekly / monthly workflow. **Read-only:** never create, update, merge or delete.

1. Pipelines: `discover_hubspot_schema` GET_PIPELINES for DEAL. If stage ids differ from `process/stage_map.csv`, stop and
   tell the Sales Director (map must be updated, with Fırat's knowledge).
2. Deals (paginate with `hs_object_id > last` until rows = `total`; never extrapolate):
   `SELECT hs_object_id, dealname, dealstage, amount_in_home_currency, createdate, closedate, notes_last_updated,
   hubspot_owner_id, closed_lost_reason, dealtype, hs_v2_date_entered_contractsent, COMPANY.name, COMPANY.industry FROM DEAL
   WHERE hs_object_id > {last} ORDER BY hs_object_id ASC LIMIT 500`
   - For speed in daily runs: open deals only (`hs_is_closed = 'false'`) + deals closed this year.
   - After SAL-HS-01: add the new properties (vertical, next action, next action date, sample sent date, lead source, deal type).
   - Collapse deals with two companies to one row (first company).
3. Tasks: open tasks (`hs_task_status != 'COMPLETED'`) with `hs_timestamp` (due), `hs_task_subject`, owner and associated deal.
4. Owners: `search_owners` for every owner id → display name; flag inactive owners holding open deals.
5. Map fields to `tools/SNAPSHOT_SCHEMA.md`: `amount_in_home_currency → amount`, `notes_last_updated → last_activity_date`,
   `hs_v2_date_entered_contractsent → proposal_date`, `dealtype` (`existingbusiness → existing`, `newbusiness → new`).
6. Save `data/snapshots/YYYY-MM-DD.json` with `"data_label": "LIVE"`, the portal id and the pull time in `source`.
7. Cross-check: `SELECT dealstage, COUNT(*) FROM DEAL WHERE hs_is_closed='false' GROUP BY dealstage` must equal the snapshot's
   open-deal counts per stage. If not, say so in the report; do not publish numbers that do not reconcile.
8. Cosmetics deals are read for reporting only (CRM hold) and flagged "data incomplete".
