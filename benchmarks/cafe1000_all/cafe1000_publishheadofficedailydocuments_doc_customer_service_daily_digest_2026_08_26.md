# Head Office Customer Service Daily Digest — 2026-08-26 16:00:00

Digest comparing HelpHub conversational volume against mirrored `cs_tickets` across 8 complaint categories, tracking SLA targets and self-service exclusions.

## 1. Terminology

| Term | Definition |
| --- | --- |
| HelpHub Ticket | Primary inbound ticket ingested into `zd_tickets` (711 rows) from omnichannel endpoints. |
| Mirrored CS Ticket | Internal escalation or mirror logged in `cs_tickets` (603 rows) and `cs_escalations` (603 rows). |
| Sub-5-min Self-Service | Tickets resolved via automated help center in < 5 minutes; excluded from operational SLA queues. |
| Goodwill Credit | Monetary appeasement recorded in `goodwill_credits` (392 records, $3,952.50 total). |

## 2. Bespoke Metric Formulas & Targets

- **Mirror Coverage Ratio** = COUNT(`cs_tickets.ticket_id`) ÷ COUNT(`zd_tickets.id`). Currently 603 ÷ 711 (84.8%).
- **First Response Time (FRT)** = AVG(TIMESTAMPDIFF(MINUTE, `zd_tickets.created_at`, `zd_ticket_comments.created_at`)) for the first public agent comment; SLA target is ≤ 15 minutes.
- **Refund-to-Complaint Ratio** = COUNT(`refund_requests.id`) [392 requests, $4,811.00] ÷ COUNT(`cs_tickets.id`) [603 tickets]. Target is < 0.70; operational actual is 0.650.
- **Goodwill Grant Rate** = COUNT(`goodwill_credits.id`) ÷ COUNT(`cs_tickets.id`). Actual is 392 ÷ 603 (65.0%), averaging $10.08 per credit.

## 3. Ticket Status & Source Mappings

| Stored value | Meaning | Included in SLA Reporting |
| --- | --- | --- |
| `zd_tickets` | Raw inbound customer inquiries (711 records, 2026-08-01 08:36:54 to 2026-08-26 10:58:08). | Yes |
| `stg_zd_tickets` | Staged tickets filtered for head office review (504 rows). Excludes 207 sub-5-minute self-service closures. | Yes |
| `fct_cs_tickets` | Star-schema curated customer service facts (407 rows, operational 2026-08-08 to 2026-08-25). | Yes |
| `cs_satisfaction_ratings` | Core CSAT table (0 rows populated; use `zd_satisfaction_ratings` with 504 rows or staging with 330 rows). | No |

## 4. Reporting Caveats

- Sub-5-minute closures account for 207 raw `zd_tickets` (711 raw minus 504 staged); exclude these when calculating agent first-response SLA metrics.
- Core `cs_ticket_messages` and `cs_ticket_tags` contain 0 rows; commentary audits must join directly to `zd_ticket_comments` (711 rows).
- Analytical tables `rpt_cs_sla_daily` (17 rows) and `agg_cs_day` (16 rows) cover history only through 2026-08-25; partial same-day tickets for 2026-08-26 require querying `zd_tickets` directly.