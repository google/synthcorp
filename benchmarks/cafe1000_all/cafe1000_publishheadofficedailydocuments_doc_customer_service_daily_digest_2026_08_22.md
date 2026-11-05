# Customer Service Daily Digest — 2026-08-22 16:00:00

Support pipeline state: 597 HelpHub inbound tickets (`zd_tickets`), 506 mirrored core tickets (`cs_tickets`), and 6 active support agents (`cs_agents`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| HelpHub Inbound | Raw conversational interaction received via Zendesk integration (`zd_tickets`). |
| Mirrored Ticket | Actionable support record persisted to operational core (`cs_tickets`). |
| Deflected Session | Self-service interaction closed under 5 minutes without agent reassignment. |
| Goodwill Credit | Non-refund operational credit logged in `goodwill_credits` (328 rows, $3,305.00). |

## 2. Metric Formulas & Targets

- **First-Response Average** = AVG(`first_reply_time_minutes` from `int_ticket_sla`); SLA compliance target is ≤ 15 minutes.
- **Self-Service Filter Rate** = (COUNT(`zd_tickets`) − COUNT(`cs_tickets`)) ÷ COUNT(`zd_tickets`); filters sub-5-minute resolutions (91 filtered).
- **Goodwill Ratio** = SUM(`amount` from `goodwill_credits`) ÷ COUNT(`refund_requests`); average credit is $10.08 against $12.01 average requested ($3,938.00 total requested across 328 requests).
- **Escalation Coverage** = COUNT(`cs_escalations`) ÷ COUNT(`cs_tickets`); exactly 1.0 ratio (506 escalation rows across 506 tickets).

## 3. Ticket Status and Resolution Encodings

| Stored Value | Meaning | Mirrored to cs_tickets |
| --- | --- | --- |
| `closed_self_service` | Resolved in < 5 minutes via HelpHub deflection; 91 tickets. | No |
| `assigned` | Queued or actively worked by one of 6 `cs_agents`. | Yes |
| `escalated` | Handed off to store/regional tier; 506 records in `cs_escalations`. | Yes |
| `resolved_refund` | Concluded with cash reversal; 328 records in `refund_requests`. | Yes |
| `resolved_goodwill` | Concluded with store credit; 328 records in `goodwill_credits`. | Yes |

*Note: All tickets map across 8 active `complaint_categories`.*

## 4. Reporting Caveats

- Inbound HelpHub tickets closed in under 5 minutes (91 sessions) are excluded from `cs_tickets`, `fct_cs_tickets`, and `int_ticket_sla`.
- Historical warehouse tables (`fct_cs_tickets` with 315 rows; `rpt_cs_sla_daily` with 13 rows) cover 2026-08-08 through 2026-08-21; same-day data for 2026-08-22 must be queried from `cs_tickets`.
- `zd_satisfaction_ratings` contains 423 external ratings, but core `cs_satisfaction_ratings` contains 0 rows due to batch replication lag.