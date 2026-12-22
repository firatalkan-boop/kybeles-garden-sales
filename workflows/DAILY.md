---
name: sales-daily
when: weekdays 08:45 TR, local scheduled task `sales-daily-run` (since 15 Dec 2026; cloud trigger disabled)
roles: Agriculture Manager → Food Manager → Cosmetics Manager → Sales Director (one run, roles labelled)
---

# Daily sales run

Read `CLAUDE.md`, then `docs/DECISIONS.md`, then the role files. `git pull` first; commit and push at the end.

1. **Snapshot** — pull HubSpot read-only per `tools/HUBSPOT_PULL.md` (open deals + deals closed this year + open tasks).
   Save `data/snapshots/YYYY-MM-DD.json`. If the reconciliation check fails, say so at the top of today's file.
1b. **Reuse, don't redo** — read what the assistant already did since the last run: newest `kybeles-garden-assistant/hubspot/log/YYYY-MM-DD.md`
   (deal notes + reminder tasks from `hubspot-email-deal-notes`, 17:00) the sales items in `tasks/open-tasks.md`, and new
   blocks in `kybeles-garden-assistant/digest/to_sales_department.md` (sales outcomes forwarded by Yapay Bey).
   Do not re-note the same threads or re-propose actions already listed there; refer to them.
1c. **WhatsApp screening** (Fırat, 22 Dec 2026: "You should make it a routine. Screening the conversations."): every weekday at the morning start of the
   AI Sales Department session, on this computer (WhatsApp Web in Chrome; no automatic schedule yet). Read-only: new replies, unanswered messages, our messages silent for 3+ days, draft
   replies and proposed HubSpot writes for Fırat. Unread chats are not opened (read receipts). No personal data in repo files.
2. **KPIs** — `python3 tools/kpi.py --snapshot data/snapshots/YYYY-MM-DD.json --json data/snapshots/YYYY-MM-DD_kpi.json`.
3. **Per vertical** (role: each manager, in turn):
   - Overdue follow-ups (tasks past due, next action past date, close date passed) — oldest first.
   - Deals that changed stage since the previous snapshot; samples older than the follow-up limit; trials without a result date.
   - New prospects worth qualifying today (max 3, from the vertical's lead sources; evidence-labelled; company level).
   - Proposed HubSpot updates (stage, amount, close date, next action) — **listed, not applied**, while HubSpot is read-only.
   - **Top 3 actions today** (action · deal · owner · why now).
   - Food: market-development mode → only inbound enquiries and the launch checklist. Cosmetics: support list for Gamze.
4. **Director check** (role: Sales Director): anything needing Fırat today (approval older than 3 days, deal at risk above the
   escalation threshold, a deadline < 72 h). If nothing: "Nothing needs Fırat today."
5. **Write** `reports/daily/YYYY-MM-DD.md` (max one screen per vertical).
6. **Deliver** only if something needs Fırat today: one short item in the assistant's Yapay Bey queue
   (`kybeles-garden-assistant/digest/to_yapay_bey.md`, format in its `routines/CLOUD_RULES.md` §3.5 — this is the one
   allowed write outside this repo, an append to a delivery queue, and only after SAL-LIVE-01). Otherwise no message;
   the weekly report carries it.

Never: send anything external, write to HubSpot (until authorised), touch cosmetics records, invent data.
