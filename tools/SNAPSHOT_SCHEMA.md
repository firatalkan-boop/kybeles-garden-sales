# Snapshot schema (input of `kpi.py` / `build_dashboard.py`)

One JSON file per run: `data/snapshots/YYYY-MM-DD.json` (git-ignored: it holds company and deal names). Fictional test
data lives in `tests/fictional/` and must carry `"data_label": "FICTIONAL"`.

```json
{
  "as_of": "YYYY-MM-DD",
  "data_label": "LIVE | FICTIONAL",
  "source": "HubSpot portal <id>, read-only pull <timestamp>",
  "currency": "TRY",
  "deals": [
    {
      "id": "123", "name": "deal name", "company": "company name", "company_industry": "FARMING",
      "vertical": "agriculture | food | cosmetics | other | (empty → keyword rules)",
      "stage_id": "HubSpot dealstage id (process/stage_map.csv)",
      "amount": 0, "createdate": "YYYY-MM-DD", "closedate": "YYYY-MM-DD",
      "last_activity_date": "YYYY-MM-DD", "next_action": "text", "next_action_date": "YYYY-MM-DD",
      "owner": "owner display name", "lead_source": "", "lost_reason": "", "deal_type": "new | existing",
      "sample_sent_date": "YYYY-MM-DD", "proposal_date": "YYYY-MM-DD", "product": ""
    }
  ],
  "tasks": [
    {"id": "9", "subject": "text", "deal_id": "123", "due_date": "YYYY-MM-DD", "status": "NOT_STARTED | COMPLETED", "owner": ""}
  ]
}
```

Fields that HubSpot does not have yet (vertical, next action, sample sent date, deal type, lead source) are left empty
until SAL-HS-01 is approved; the engine then falls back to keyword classification, `closedate` and
`hs_v2_date_entered_contractsent` for `proposal_date`, and reports missing next actions as a data gap.
No person names, e-mails or phone numbers in a snapshot (owner display name is the only person field).
