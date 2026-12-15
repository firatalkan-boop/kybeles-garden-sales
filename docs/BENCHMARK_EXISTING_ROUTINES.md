# Benchmark: existing sales routines (14 Dec 2026)

Request (Fırat, 14 Dec 2026): "You can talk with Yapay Bey. We already follow many routines for sales operation. You can
benchmark and use them."
Sources read: `kybeles-garden-assistant` (latest main, 14 Dec): `routines/`, `memory/`, `tasks/open-tasks.md`,
`knowledge/history/`. Questions sent to Yapay Bey on 14 Dec 2026 (see §4); answers still pending.

## 1. Routines already running: Sales reuses them and does not rebuild them

| Assistant routine | What it does | How Sales uses it |
|---|---|---|
| `hubspot-email-deal-notes` (daily 17:00) | Reads customer e-mails, writes Turkish deal notes, creates reminder tasks and new agri companies/contacts, follows up its own tasks | The daily run reads its log (`hubspot/log/`) first and does not re-note threads (`workflows/DAILY.md` 1b). Until SAL-HS-01, this routine is how notes and tasks get into HubSpot. |
| `hubspot-company-enrichment` (daily 18:00) | Fills empty company fields for agri and cosmetics companies | Sales relies on it for company data and does not enrich companies itself |
| `hubspot-crm-monthly` (2nd of the month, from Jan 2027) | Monthly KPIs by METHOD.md (conversion, win rate, staleness, data quality) | `workflows/MONTHLY.md` takes its numbers and adds only targets vs. invoices and the action plan |
| `cosmetics-news-brief`, `investor-news-screening`, `program-calls-daily-check` | Market and competitor signals | Input for each vertical's `intel.md` (read only) |
| Morning digest / `digest/to_yapay_bey.md` queue | Delivers one-pagers to Fırat | The only delivery channel Sales uses (after SAL-LIVE-01) |

## 2. Standing rules adopted (FOUNDER, in assistant memory and history)

| Rule | Where it now lives in this repo |
|---|---|
| Write a CRM entry after every outreach: a Turkish deal note plus a follow-up task | CLAUDE.md §4b, `org/_vertical-manager-common.md` |
| Customer follow-ups go by WhatsApp; show Fırat the draft first; no sign-off; ask for an e-mail address; open with thanks, no apology | same |
| Send outreach on weekdays only; timed e-mails only via Gmail "Schedule send"; discuss drafts before scheduling | same |
| Never set deadlines for people or teams; HubSpot task dates are plain reminders | Templates: "Due" changed to "Reminder (only if Fırat set it)"; playbook timings relabelled as reminders |
| Check the contact history before proposing anyone | `org/_vertical-manager-common.md` |
| Agri brands buy raw material with no product licence, so licensing is not an objection | `org/agriculture-manager.md` (licensing removed from the objections) |
| Algaenizer™ appears as a separate service block, then links to Next Algae™; partner proposals have 2–3 priorities and always include Algaenizer™ | `org/_vertical-manager-common.md` |
| Fırat's title is Co-Founder; never write "tanışmak"; meet competitors at fairs, never e-mail them | same |
| Each new order is its own deal; never merge deals | CLAUDE.md §4b |
| Offers to customers on WhatsApp go as one tall combined JPEG (FOUNDER, 14 Oct) | Noted here; to be confirmed for the quote workflow |

## 3. Tension to resolve (Fırat decides)
- **Act without asking vs. read-only.** The assistant has standing approval for internal, reversible HubSpot work (notes,
  tasks, new agri companies). Sales stays read-only until SAL-HS-01. Proposed: Sales does not write notes or tasks at all,
  because the assistant already does. SAL-HS-01 then covers only the stage/property configuration. No change until Fırat
  says so.
- **Price sources.** "Next Algae Fiyat Tablosu" (May 2026) and the cosmetics price lists are inconsistent (history, 5 Nov:
  Pulse 87.60 vs 176.40 USD). Sales quotes no price until Fırat confirms one current list per vertical.

## 4. Yapay Bey's answers (received 15 Dec 2026, `kybeles-garden-assistant/digest/to_sales_department.md`)
- **Undocumented practices:** nothing goes out until Fırat approves the exact text. Follow-ups go by WhatsApp. Every agri proposal → a deal with Amount, plus a note and a task. Samples only when asked and convinced. Growtech tasks were closed 18 Nov; reopen the deal when a lead replies. Outreach Mon–Fri only. ™ on every product name.
- **Prices:** the Next Algae™ price list (May 2026) is the basis for 2027. No agreed Algaenium™ list; texts use "about USD 150/L wholesale, priced per active and volume". Confirm with Fırat before quoting.
- **Cosmetics:** HubSpot hold stays. No record of how Gamze works her leads: ask Fırat.
- **Distributors:** nothing beyond the repo. Never mention the Hydro Kimya negotiation outward.
- **Works:** one-page PNG briefs, direct yes/no questions, doing internal work without asking. **Doesn't work:** deadlines for people, broadcasts, passive "waiting for your go" lines, saying something wasn't sent without checking every channel.
- **Delivery:** cloud → `digest/to_yapay_bey.md`. Outcomes Fırat gives Yapay Bey come to Sales via `digest/to_sales_department.md` (read it every run).
- **Handover confirmed** by Fırat to Yapay Bey ("Yes, hand over"). 21 lines in open-tasks are marked → Sales. Yapay Bey keeps writing HubSpot notes and tasks after sends.
