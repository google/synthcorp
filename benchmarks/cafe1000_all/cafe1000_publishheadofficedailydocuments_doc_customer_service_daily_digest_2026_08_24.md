# Customer Service Performance Daily Digest — 2026-08-24 16:00:00

Digest comparing HelpHub conversational tickets against mirrored operational support tickets across 8 complaint categories.

## Terminology

| Term | Definition |
| --- | --- |
| HelpHub Volume | Raw inbound customer inquiries captured in `zd_tickets` (651 rows). |
| Mirrored Ticket | Internal operational issue logged into `cs_tickets` (552 rows). |
| Deflection Filter | Inbound tickets closed within 5 minutes via self-service; omitted from `cs_tickets` (99 tickets). |
| Escalation Record | Mirrored ticket forwarded to Tier-2 support in `cs_escalations` (552 rows). |

## Metric Formulas and Thresholds

- **First-Response Minutes (FRT)** = AVG(`first_reply_time_minutes`) in `int_ticket_sla` evaluated against targets in `zd_sla_policies` (2 policies defined).
- **Self-Service Deflection Rate** = (COUNT(`zd_tickets.id`) − COUNT(`cs_tickets.id`)) ÷ COUNT(`zd_tickets.id`), evaluating to 15.21% (99 ÷ 651).
- **Escalation Coverage Rate** = COUNT(`cs_escalations.id`) ÷ COUNT(`cs_tickets.id`), operating at 100.0% (552 ÷ 552).
- **Goodwill Issuance Rate** = COUNT(`goodwill_credits.id`) ÷ COUNT(`cs_tickets.id`), reading 358 credits against 552 tickets (64.86%).

## Status Code and Category Encodings

| Stored Value | Meaning | Counts Toward Daily SLA |
| --- | --- | --- |
| `zd_tickets` | Raw inbound HelpHub conversation (651 rows) | No |
| `filtered_deflected` | Closed < 5 minutes via self-service (99 tickets) | No |
| `cs_tickets` | Mirrored ticket assigned across 8 `complaint_categories` (552 rows) | Yes |
| `cs_escalations` | Tier-2 escalation handled by 6 `cs_agents` (552 rows) | Yes |
| `fct_cs_tickets` | Partitioned warehouse core ticket fact (357 rows) | Yes |

## Reporting Caveats

- HelpHub conversation collection runs from 2026-08-01 08:36:54 to 2026-08-24 10:58:46; queries after 10:58:46 reflect zero new inbound volume.
- Exactly 99 tickets from `zd_tickets` are filtered out of `cs_tickets` due to sub-5-minute self-service resolution.
- 100% of internal tickets (552 of 552) are escalated in `cs_escalations` across 6 assigned agents in `cs_agents`.
- Inbound dispute concessions are tracked via 358 `refund_requests` ($4,317.50) and 358 `goodwill_credits` ($3,617.50).