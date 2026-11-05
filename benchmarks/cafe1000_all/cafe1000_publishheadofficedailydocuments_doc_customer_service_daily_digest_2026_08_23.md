# Head Office Customer Service Daily Digest — 2026-08-23 16:00:00

## Terminology

| Term | Definition |
| --- | --- |
| HelpHub Conversation | Raw inbound omni-channel interaction recorded in `zd_tickets` (624 rows). |
| Mirrored Ticket | Escalated support incident synced to core operations in `cs_tickets` (529 rows). |
| Self-Service Deflection | Inbound session closed in < 5 minutes without human agent assignment. |
| Escalation File | Secondary incident investigation logged in `cs_escalations` (529 rows). |

## Bespoke Metrics & Thresholds

- **Self-Service Deflection Rate** = (`COUNT(zd_tickets.id)` − `COUNT(cs_tickets.id)`) ÷ `COUNT(zd_tickets.id)`. Base values: (624 − 529) ÷ 624 = 15.22% filtered out.
- **First-Response SLA Average** = AVG(`first_responded_at` − `created_at`) in minutes calculated across `int_ticket_sla` (355 rows) against policy targets in `zd_sla_policies` (2 rows).
- **Goodwill Variance Ratio** = SUM(`goodwill_credits.amount`) ÷ SUM(`refund_requests.amount`), reading 343 credit records totaling $3,460.00 against 343 refund requests totaling $4,110.50 (84.17%).
- **Agent Escalation Saturation** = `COUNT(cs_escalations.id)` ÷ `COUNT(cs_tickets.id)`, reading exactly 529 escalations across 529 mirrored tickets (1.00 ratio).

## Status and Classification Encodings

| Stored Value | Meaning | SLA Qualifying |
| --- | --- | --- |
| `NEW` | Unassigned ticket logged in staging (`stg_zd_tickets`: 418 rows). | No |
| `OPEN` | Active investigation assigned across 6 active agents in `cs_agents`. | Yes |
| `PENDING` | Awaiting customer documentation or internal escalation feedback. | Yes |
| `SOLVED` | Resolved ticket pending final close window. | Yes |
| `CLOSED` | Terminal state; excluded if duration < 5 minutes (95 deflected rows). | Yes |

## Reporting Caveats

- Inbound conversation logs in `zd_tickets` run from 2026-08-01 08:36:54 to 2026-08-23 10:54:49, but downstream SLA mart tables (`rpt_cs_sla_daily`, 14 rows) cover only 2026-08-08 to 2026-08-22.
- 95 sub-5-minute self-service sessions are excluded from core replication (624 `zd_tickets` vs 529 `cs_tickets`).
- Supporting detail tables `cs_ticket_messages` and `cs_ticket_tags` contain 0 rows; comment audit text remains strictly in `zd_ticket_comments` (624 rows).
- Ticket distribution partitions across exactly 8 categories in `complaint_categories`.