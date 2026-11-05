# Head Office Customer Service Daily Digest — 2026-08-18 16:00:00

Digest comparing HelpHub inbound interactions (`zd_tickets`: 476 rows) against core customer service records (`cs_tickets`: 403 rows, `fct_cs_tickets`: 211 rows) across 8 complaint categories.

## 1. Terminology

| Term | Definition |
| --- | --- |
| HelpHub Volume | Raw inbound customer inquiries logged in `zd_tickets` (476 rows, 2026-08-01 08:36:54 to 2026-08-18 10:58:51). |
| Mirrored Ticket | Core service issue ingested into `cs_tickets` (403 rows) and escalated via `cs_escalations` (403 rows). |
| Self-Service Deflection | Ticket closed in < 5 minutes via automated HelpHub flow without agent assignment; excluded from `fct_cs_tickets`. |
| Remediation Payout | Direct customer payout logged in `refund_requests` (261 rows, $3,095.00) or `goodwill_credits` (261 rows, $2,612.50). |

## 2. Bespoke Metrics & Thresholds

- **Deflection Ratio** = (`zd_tickets` count − `cs_tickets` count) ÷ `zd_tickets` count; evaluates self-service deflection (73 tickets filtered out, 15.3% deflection).
- **First Response Time (FRT)** = AVG(`first_response_time_minutes`) in `int_ticket_sla`; threshold target is ≤ 15 minutes under both `zd_sla_policies`.
- **First-Contact Resolution Rate** = COUNT(`ticket_id`) WHERE `reopen_count = 0` AND `status = 'RESOLVED'` ÷ COUNT(`ticket_id`) from `fct_cs_tickets`.
- **CS Goodwill Allowance** = SUM(`amount`) from `goodwill_credits` ($2,612.50 total across 261 records, averaging $10.01 per credit).

## 3. Ticket Status & Category Encodings

| Stored value | Meaning | Included in SLA Reporting |
| --- | --- | --- |
| `RESOLVED` | Final resolution provided by one of 6 `cs_agents`. | Yes |
| `PENDING_CUSTOMER` | Awaiting customer verification; SLA timer paused. | Yes |
| `ESCALATED` | Pushed to regional management via `cs_escalations`. | Yes |
| `SELF_SERVED` | Sub-5-minute automated closure without agent assignment. | No |

## 4. Reporting Caveats

- Warehouse fact table `fct_cs_tickets` contains 211 curated tickets spanning 2026-08-08 through 2026-08-17; tickets from 2026-08-18 remain in raw ingestion (`zd_tickets`).
- Exactly 73 inbound HelpHub sessions were resolved in under 5 minutes and excluded from `cs_tickets` to prevent skewing agent response averages.
- CS satisfaction ratings in `zd_satisfaction_ratings` cover 338 responses, while core operational tables log 0 standalone CSR ratings.