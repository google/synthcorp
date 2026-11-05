# Customer Service Daily Digest — 2026-08-20

Operational snapshot at 2026-08-20 16:00:00: 535 raw HelpHub tickets (`zd_tickets`), 453 mirrored core tickets (`cs_tickets`), and 453 escalations (`cs_escalations`) managed by 6 agents across 8 complaint categories.

## 1. Terminology

| Term | Definition |
| --- | --- |
| HelpHub Inbound | Inbound customer conversations created in `zd_tickets` (535 rows total). |
| Mirrored CS Ticket | Production support ticket ingested into `cs_tickets` (453 rows). |
| Self-Service Deflection | Inbound interaction resolved in < 5 minutes; excluded from `cs_tickets`. |
| Escalation Record | Specialized support review tracked 1:1 in `cs_escalations` (453 rows). |

## 2. Bespoke Metrics & SLA Targets

- **Deflection Rate** = (`COUNT(zd_tickets.id)` − `COUNT(cs_tickets.id)`) ÷ `COUNT(zd_tickets.id)`. Stored total: (535 − 453) ÷ 535 = 15.33% deflected.
- **First-Response SLA** = AVG(`first_reply_time_minutes`) in `int_ticket_sla` against target ≤ 15.0 minutes defined in `zd_sla_policies` (2 active policies).
- **Goodwill Recovery Ratio** = SUM(`goodwill_credits.amount`) ÷ SUM(`refund_requests.amount`). Evaluates credit issuance: $2,947.50 goodwill ÷ $3,497.00 refunds = 84.29% across 294 matched requests.
- **CSAT Response Coverage** = `COUNT(zd_satisfaction_ratings.id)` ÷ `COUNT(zd_tickets.id)` = 380 ÷ 535 (71.03%).

## 3. Status Encodings

| Stored value | Meaning | Included in SLA metrics |
| --- | --- | --- |
| `closed` | Final resolution reached; ticket locked. | Yes |
| `solved` | Agent marked completed; pending customer confirmation. | Yes |
| `open` | Assigned to agent; actively consuming SLA clock. | Yes |
| `pending` | Awaiting customer response; SLA clock paused. | No |
| `deflected` | Auto-resolved in < 5 minutes; purged before `cs_tickets`. | No |

## 4. Reporting Caveats

- `zd_tickets` window runs 2026-08-01 08:36:54 through 2026-08-20 10:58:57; exactly 82 sub-5-minute self-service interactions are filtered out of `cs_tickets`.
- Downstream warehouse table `fct_cs_tickets` contains 252 partitioned rows covering 2026-08-08 to 2026-08-19 only; it does not reflect 2026-08-20 intraday tickets.
- All 294 refund requests ($3,497.00) have an exact matching goodwill credit row ($2,947.50); never query them with `FULL OUTER JOIN`.
- CS escalations map 1:1 to mirrored tickets (453 rows each) across the 6 support agents (`cs_agents`).