# Head Office Customer Service Daily Digest — 2026-08-07

Omni-channel operational state at 2026-08-07 16:00:00 across 6 active agents (`cs_agents`) and 8 complaint categories (`complaint_categories`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| HelpHub Volume | Raw inbound interactions ingested into Zendesk (`zd_tickets`: 179 rows). |
| Mirrored CS Ticket | Valid customer support tickets synchronized to relational storage (`cs_tickets`: 151 rows). |
| Self-Service Deflection | Inbound interactions resolved or abandoned in < 5 minutes (28 filtered sessions). |
| Goodwill Credit | Discretionary customer compensation (`goodwill_credits`: 98 records totaling $1,037.50). |

## 2. Bespoke Metrics & Thresholds

- **First-Response Average** = AVG(`first_response_minutes`) from `zd_tickets`. SLA target: ≤ 15.0 minutes against 2 active policies (`zd_sla_policies`).
- **Deflection Ratio** = (COUNT(`zd_tickets`) − COUNT(`cs_tickets`)) ÷ COUNT(`zd_tickets`). Evaluated at 15.64% (28 deflected ÷ 179 inbound).
- **Escalation Mirroring Rate** = COUNT(`cs_escalations`) ÷ COUNT(`cs_tickets`). Stored at exactly 100.0% (151 escalations ÷ 151 tickets).
- **Goodwill Issuance Ratio** = SUM(`goodwill_credits.amount`) ÷ SUM(`refund_requests.amount`). Current ratio: 91.05% ($1,037.50 ÷ $1,139.50 across 98 pairs).

## 3. Status and Resolution Encodings

| Stored value | Meaning | Included in Performance KPI |
| --- | --- | --- |
| `DEFLECTED` | Closed < 5 min via self-service; bypassed `cs_tickets` (28 rows) | No |
| `OPEN` | Unresolved ticket pending action within `zd_tickets` | Yes |
| `PENDING` | Awaiting customer response or store follow-up | Yes |
| `SOLVED` | Resolved issue logged in `cs_tickets` / `zd_tickets` | Yes |
| `ESCALATED` | Pushed to supervisor or store level (`cs_escalations`: 151 rows) | Yes |

## 4. Reporting Caveats

- HelpHub recorded 179 tickets (`zd_tickets`) between 2026-08-01 08:36:54 and 2026-08-07 10:59:11; exactly 28 sub-5-minute self-service closures were excluded from `cs_tickets` (151 rows).
- Direct CS ticket commentary and macros remain externalized: `cs_ticket_messages` and `cs_ticket_tags` have 0 rows, while `zd_ticket_comments` holds 179 rows and `zd_macros` holds 10 rows.
- CSAT response reporting reflects only `zd_satisfaction_ratings` (126 rows); internal `cs_satisfaction_ratings` holds 0 rows.
- No new tickets were logged between 10:59:11 and the 16:00:00 snapshot timestamp.