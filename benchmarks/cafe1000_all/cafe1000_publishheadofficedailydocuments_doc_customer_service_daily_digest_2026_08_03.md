# Customer Service Daily Digest — 2026-08-03 16:00:00

Snapshot covering 2026-08-01 08:36:54 to 2026-08-03 10:51:56: 79 inbound HelpHub conversations (`zd_tickets`) against 67 mirrored operational tickets (`cs_tickets`) managed by 6 agents across 8 complaint categories.

## 1. Terminology

| Term | Definition |
| --- | --- |
| HelpHub Inbound | Upstream conversational interaction logged in `zd_tickets` (79 rows). |
| Mirrored Ticket | Qualified operational support issue ingested into `cs_tickets` (67 rows). |
| Self-Service Deflection | Conversational session resolved in < 5 minutes without agent routing. |
| Escalation Link | Support tier referral tracked in `cs_escalations` (67 rows). |

## 2. Bespoke Metrics and Thresholds

- **Deflection Volume** = COUNT(`zd_tickets.ticket_id`) − COUNT(`cs_tickets.ticket_id`); filtered out 12 sessions closed in under 5 minutes.
- **First-Response Minute Average** = AVG(`zd_ticket_comments.created_at` − `zd_tickets.created_at`) benchmarked against `zd_sla_policies` (2 policies active).
- **Escalation Coverage** = COUNT(`cs_escalations.id`) ÷ COUNT(`cs_tickets.id`); 67 of 67 operational tickets possess mirrored escalation tracking.
- **Customer Remediation Total** = SUM(`refund_requests.amount`) ($585.00 across 44 requests) + SUM(`goodwill_credits.amount`) ($490.00 across 44 credits).

## 3. Status Encodings and Mirrored Categories

| Stored value | Meaning | Included in SLA metrics |
| --- | --- | --- |
| `cs_tickets` | Active mirrored support ticket (67 rows). | Yes |
| `sub_5min_closed` | Filtered self-service deflection (12 rows). | No |
| `complaint_categories` | Core complaint taxonomy (8 registered types). | Yes |
| `zd_satisfaction_ratings` | Upstream CSAT response (56 submitted rows). | Yes |

## 4. Reporting Caveats

- Exactly 12 of the 79 HelpHub conversations were closed within 5 minutes and excluded from `cs_tickets`.
- `zd_tickets` timestamp activity ends at 2026-08-03 10:51:56; no inbound tickets arrived between 10:51:56 and 16:00:00.
- All 44 `goodwill_credits` ($11.14 average) pair directly with 44 `refund_requests` ($13.30 average).
- CSAT ratings exist solely upstream in `zd_satisfaction_ratings` (56 rows); internal table `cs_satisfaction_ratings` contains 0 rows.