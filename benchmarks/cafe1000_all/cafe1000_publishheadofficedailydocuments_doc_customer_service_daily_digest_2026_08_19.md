# Customer Support Operational Reference Digest (2026-08-19 16:00:00)

Omni-channel digest reconciling raw conversational volume against mirrored core tickets across 8 complaint categories, 6 CS agents, and 2 SLA policies.

## 1. Terminology

| Term | Definition |
| --- | --- |
| HelpHub Raw Volume | Conversational interactions logged in `zd_tickets` (501 rows total, 2026-08-01 08:36:54 to 2026-08-19 10:58:58). |
| Mirrored CS Ticket | Internal support case ingested into `cs_tickets` (424 rows) and evaluated in `cs_escalations` (424 rows). |
| First-Response Time | Minutes elapsed between ticket submission and initial agent touch logged in `int_ticket_sla` (252 rows). |
| Self-Service Deflection | Ticket closed within 300 seconds (sub-5-minute) via automated macros without agent escalation. |

## 2. Metric Formulas & SLA Targets

- **Mirroring Rate** = `COUNT(cs_tickets.ticket_id)` ÷ `COUNT(zd_tickets.id)`. Base state is 424 ÷ 501 (84.63%).
- **First-Response Average** = `AVG(first_reply_time_minutes)` from `int_ticket_sla`. Target threshold is ≤ 15.0 minutes.
- **Escalation Rate** = `COUNT(cs_escalations.escalation_id)` ÷ `COUNT(cs_tickets.ticket_id)`. Ground truth reflects 424 mirrored escalations across 6 `cs_agents`.
- **Goodwill Recovery Value** = `SUM(amount)` from `goodwill_credits` ($2,737.50 across 275 records; mean $9.95) and `refund_requests` ($3,272.00 across 275 records; mean $11.90).

## 3. Support Status & Category Encodings

| Stored Value | Meaning | Counts Toward SLA Metrics |
| --- | --- | --- |
| `stg_zd_tickets` | Staged raw helpdesk records (297 rows). | No (raw staging) |
| `fct_cs_tickets` | Production fact table tickets (231 rows). | Yes |
| `sub_5min_closed` | Self-service deflection (< 5 min duration). Excluded from queue. | No |
| `escalated` | Routed to `cs_escalations` Tier-2/franchise review (424 rows). | Yes |

## 4. Reporting Caveats

- Fast closures (< 300 seconds) bypass `cs_tickets` ingestion, accounting for the gap between 501 HelpHub conversations and 424 mirrored tickets.
- Operational metrics in `rpt_cs_sla_daily` and `agg_cs_day` cover 10 daily partitions spanning 2026-08-08 through 2026-08-18; 2026-08-19 remains partial at the 16:00:00 simulation cutoff.
- Customer satisfaction ratings are partially sampled: `stg_zd_satisfaction_ratings` contains 184 responses out of 356 in `zd_satisfaction_ratings`, while core `cs_satisfaction_ratings` holds 0 rows.
- Refund request sums in `refund_requests` ($3,272.00) differ from in-store POS refunds in `refunds` (32 records, $168.00).