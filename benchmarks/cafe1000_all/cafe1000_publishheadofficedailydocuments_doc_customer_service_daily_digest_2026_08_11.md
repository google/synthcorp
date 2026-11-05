# Head Office Customer Service Daily Digest — 2026-08-11 16:00:00

Digest covers HelpHub Zendesk conversations mirrored into customer service operational tables, spanning 2026-08-01 08:36:54 to 2026-08-11 10:56:27 across 8 complaint categories and 6 support agents.

## 1. Terminology

| Term | Definition |
| --- | --- |
| HelpHub Conversation | Raw inbound customer ticket ingested via Zendesk (`zd_tickets`, 293 rows). |
| Mirrored CS Ticket | Inbound ticket replicated into internal operations (`cs_tickets`, 248 rows). |
| Deflected Session | Ticket resolved in < 5 minutes via self-service; dropped prior to `cs_tickets` mirroring. |
| Escalated Case | Mirrored ticket forwarded to senior queue (`cs_escalations`, 248 rows). |

## 2. Metric Formulas & Targets

- **First-Response Minutes** = AVG(`first_responded_at` − `created_at`) from `int_ticket_sla`. Target SLA is < 15.0 minutes.
- **Deflection Ratio** = (COUNT(`zd_tickets.id`) − COUNT(`cs_tickets.id`)) ÷ COUNT(`zd_tickets.id`). Baseline removes 45 of 293 inbound records (15.36%).
- **Goodwill Issuance Ratio** = SUM(`goodwill_credits.amount`) ÷ SUM(`refund_requests.amount`). Stored at $1,667.50 issued against $1,856.50 requested across 161 disputes.
- **CSAT Coverage** = COUNT(`zd_satisfaction_ratings.id`) ÷ COUNT(`zd_tickets.id`). Currently 206 ratings across 293 HelpHub tickets (70.31%).

## 3. Resolution Status Encodings

| Stored Value | Meaning | Counts in SLA Digest |
| --- | --- | --- |
| `closed` | Resolved ticket retained in mirrored queue; 248 rows in `cs_tickets`. | Yes |
| `solved` | Agent marked completed, awaiting final archive. | Yes |
| `open` | Active ticket pending agent assignment across `cs_agents` (6 agents). | Yes |
| `sub_5min` | Self-service deflection (< 300 seconds); filtered out (45 tickets). | No |

## 4. Reporting Caveats

- Filtering logic drops exactly 45 tickets from `zd_tickets` (293 rows) to `cs_tickets` (248 rows) due to the 5-minute self-service rule.
- Daily aggregate tables `agg_cs_day` and `rpt_cs_sla_daily` cover a 3-day reporting window (2026-08-08 to 2026-08-10) totaling 63 tickets in `fct_cs_tickets`.
- Table `cs_ticket_messages` and `cs_ticket_tags` have 0 rows; comment timing must be calculated from `zd_ticket_comments` (293 rows).
- Every mirrored ticket has an escalation record (`cs_escalations` has 248 rows matching `cs_tickets`).