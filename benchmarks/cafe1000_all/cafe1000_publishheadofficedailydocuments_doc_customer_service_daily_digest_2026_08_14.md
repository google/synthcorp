# Customer Service Performance Digest — 2026-08-14

## Terminology

| Term | Definition |
| --- | --- |
| HelpHub Inbound | Raw conversational intake stored in `zd_tickets` (365 rows, 2026-08-01 08:36:54 to 2026-08-14 10:59:07). |
| Mirrored Ticket | Core support issue ingested into `cs_tickets` (309 rows); excludes deflected sessions. |
| Self-Service Deflection | Ticket closed within 5 minutes of creation without agent message participation. |
| Escalation Record | Formal tier tracking entry logged in `cs_escalations` (309 rows). |

## Metric Formulas and Thresholds

- **First-Response Time (FRT)** = (`first_responded_at` − `created_at`) in integer minutes from `cs_tickets`. Internal SLA target is ≤ 15 minutes.
- **Deflection Exclusion Count** = COUNT(`zd_tickets`) − COUNT(`cs_tickets`). Filters exactly 56 sub-5-minute self-service tickets (365 raw down to 309 mirrored).
- **Goodwill Credit Ratio** = COUNT(`goodwill_credits.credit_id`) ÷ COUNT(`cs_tickets.ticket_id`). Context posts 201 credits totaling $2,052.50 (mean $10.21) across 309 tickets.
- **Refund Request Rate** = COUNT(`refund_requests.request_id`) ÷ COUNT(`cs_tickets.ticket_id`). Context posts 201 refund requests totaling $2,387.50 (mean $11.88).

## Status Encodings

| Stored Value | Meaning | Counts Toward cs_tickets |
| --- | --- | --- |
| `open` | Ticket active and awaiting triage or agent action. | Yes |
| `pending` | Agent response sent; awaiting customer or third-party input. | Yes |
| `resolved` | Agent marked remediation complete; eligible for reopening. | Yes |
| `closed` | Final administrative resolution; locked from edits. | Yes |
| `deflected` | Self-service resolution completed under 5 minutes. | No |

## Reporting Caveats

- `fct_cs_tickets` and `int_ticket_sla` contain 137 rows spanning 2026-08-08 through 2026-08-13; intra-day records up to 2026-08-14 16:00:00 exist only in raw source tables.
- `cs_escalations` matches `cs_tickets` 1-to-1 at 309 rows; every mirrored ticket generated an escalation audit row.
- Complaint distribution is partitioned across 8 active entries in `complaint_categories` and serviced by 6 representatives in `cs_agents`.
- Raw survey feedback in `zd_satisfaction_ratings` has 257 rows, whereas downstream `stg_zd_satisfaction_ratings` has ingested only 85 rows.