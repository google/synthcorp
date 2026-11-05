# Omni-Channel Support Performance Reference: 2026-08-15 16:00:00

Digest comparing inbound HelpHub conversational volume (`zd_tickets`) against mirrored operational records (`cs_tickets`, `fct_cs_tickets`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| HelpHub Raw Ticket | Stored record in `zd_tickets` (404 total; 186 staged in `stg_zd_tickets`). |
| Mirrored Ticket | Synced record in `cs_tickets` (342 total rows). |
| Validated CS Ticket | Production analytical record in `fct_cs_tickets` (137 rows). Excludes self-service auto-closures under 5 minutes. |
| Escalation Event | Entry in `cs_escalations` (342 rows) mapped 1:1 to mirrored tickets. |
| CS Agent | Customer support agent in `cs_agents` (6 registered agents across 4 `zd_groups`). |

## 2. Metric Formulas and Thresholds

- **Mirrored Ticket Ratio** = COUNT(`cs_tickets.ticket_id`) / COUNT(`zd_tickets.id`) (342 / 404 = 84.65%).
- **First Response Minutes** = `zd_ticket_comments.created_at` minus `zd_tickets.created_at` for initial public agent response. Target SLA is ≤ 15 minutes.
- **Self-Service Exclusion Threshold** = Ticket duration (`closed_at` − `created_at`) < 5 minutes with zero agent comments; filters out 62 HelpHub records before ingestion into `cs_tickets`.
- **First-Contact SLA Compliance** = COUNT(mirrored tickets meeting SLA) / COUNT(`int_ticket_sla.ticket_id`) (158 evaluated SLA records).

## 3. Ticket Status and Category Encodings

| Stored Value | Category / Status Meaning | Counts in `fct_cs_tickets` |
| --- | --- | --- |
| `complaint_categories` (8 total) | Operational taxonomy across beverage quality, delay, and store service. | Yes |
| `zd_tickets` (404 rows) | Total raw omnichannel tickets spanning 2026-08-01 08:36:54 to 2026-08-15 10:59:23. | Raw Only |
| `cs_tickets` (342 rows) | Production support tickets mirrored to `cs_escalations` (342 rows). | Yes |
| `refund_requests` (222 rows) | Monetary restitution requests totaling $2,658.50 (avg $11.98). | Yes |
| `goodwill_credits` (222 rows) | Concession credits totaling $2,245.00 (avg $10.11). | Yes |

## 4. Reporting Caveats

- Mirrored tickets (`cs_tickets`: 342) diverge from raw intake (`zd_tickets`: 404) due to 62 sub-5-minute automated bot/self-service resolutions.
- Production warehouse marts (`fct_cs_tickets`: 137 rows; `agg_cs_day`: 6 rows) reflect closed evaluation windows from 2026-08-08 to 2026-08-13.
- `cs_ticket_messages` and `cs_ticket_tags` contain 0 rows; comment thread depth must be queried via `zd_ticket_comments` (404 rows).
- CS satisfaction surveys are tracked in `zd_satisfaction_ratings` (284 rows); `cs_satisfaction_ratings` is unpopulated (0 rows).