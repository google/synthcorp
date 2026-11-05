# Customer Service Daily Digest — 2026-08-16 16:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| HelpHub Volume | Raw inbound customer conversations recorded in `zd_tickets` (419 rows). |
| Mirrored Ticket | Escalated support incident synchronized into core `cs_tickets` (355 rows). |
| Self-Service Deflection | HelpHub sessions resolved in < 5 minutes without agent reassignment. |
| Goodwill Credit | Discretionary concession issued in `goodwill_credits` (230 rows, $2,332.50 total). |

## 2. Bespoke Metrics & Thresholds

- **Deflected Volume** = COUNT(`zd_tickets`) − COUNT(`cs_tickets`); exactly 64 tickets filtered out due to sub-5-minute self-service closure.
- **First-Response Average** = AVG(`first_response_minutes`) from `int_ticket_sla`; evaluated across 191 tracked SLA records against the 15-minute SLA target.
- **Escalation Coverage** = COUNT(`cs_escalations`) ÷ COUNT(`cs_tickets`); 355 escalations across 355 core tickets distributed over 6 `cs_agents` and 8 `complaint_categories`.
- **Goodwill Payout Ratio** = SUM(`amount` from `goodwill_credits`) ÷ SUM(`amount` from `refund_requests`); evaluates $2,332.50 against $2,763.00 across 230 matched requests ($10.14 vs $12.01 average).

## 3. Status Code and Ticket Encodings

| Stored value | Meaning | Counts toward SLA Digest |
| --- | --- | --- |
| `zd_tickets` | Inbound conversational intake (419 raw interactions). | No (intake baseline) |
| `cs_tickets` | Mirrored tier-2/tier-3 service tickets (355 active rows). | Yes |
| `cs_escalations` | Routed agent intervention events (355 active rows). | Yes |
| `sub_5min_deflection` | Automated/self-service closure < 5 minutes (64 rows). | No |
| `fct_cs_tickets` | Warehouse modeled ticket grain (170 reporting rows). | Yes |

## 4. Reporting Caveats

- `rpt_cs_sla_daily` and `agg_cs_day` contain 7 complete historical reporting dates spanning 2026-08-08 through 2026-08-15; 2026-08-16 intraday records remain unclosed.
- `fct_cs_tickets` captures 170 completed analytical rows; do not reconcile directly against operational `cs_tickets` (355 rows) without filtering by partition date.
- 64 raw HelpHub contacts resolved in under 5 minutes are excluded from first-response SLA targets and agent scorecards.
- Customer satisfaction surveys (`customer_surveys`, 16 rows) closed on 2026-08-14; ratings for subsequent tickets are pending batch ingestion.