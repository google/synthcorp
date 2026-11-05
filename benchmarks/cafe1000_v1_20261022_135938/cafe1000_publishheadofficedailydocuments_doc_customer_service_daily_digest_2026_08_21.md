# Head Office Customer Service Daily Digest — 2026-08-21

## 1. Terminology

| Term | Definition |
| --- | --- |
| HelpHub Inbound | Raw omni-channel customer interaction recorded in `zd_tickets` (575 rows, window 2026-08-01 08:36:54 to 2026-08-21 10:59:36). |
| Mirrored cs_ticket | Escalated internal service ticket mirrored into `cs_tickets` (487 rows) and `cs_escalations` (487 rows). |
| Self-Service Closure | HelpHub conversational session resolved in under 5 minutes without routing to agent queue. |
| Goodwill Credit | Discretionary customer compensation logged in `goodwill_credits` (316 rows, $3,197.50 gross). |

## 2. Metrics & Thresholds

- **First-Response Minutes (FRT)** = (`first_responded_at` − `created_at`) in minutes from `int_ticket_sla`. SLA targets are configured in `zd_sla_policies` (2 rows).
- **Daily SLA Breach Rate** = SUM(breached tickets) ÷ COUNT(`ticket_id`) from `rpt_cs_sla_daily` (12 rows, window 2026-08-08 to 2026-08-20).
- **Self-Service Deflection Count** = Total `zd_tickets` (575) − Total mirrored `cs_tickets` (487) = 88 filtered sessions.
- **Escalation Coverage Ratio** = COUNT(`cs_escalations`) ÷ COUNT(`cs_tickets`), currently 487 ÷ 487 (1.00) assigned across 6 agents in `cs_agents`.

## 3. Status Encodings

| Stored Value | Meaning | Counts in SLA Reporting |
| --- | --- | --- |
| `OPEN` | Active ticket awaiting tier-1 agent response or investigation. | Yes |
| `PENDING` | Awaiting customer feedback or third-party store input. | Yes |
| `RESOLVED` | Completed inquiry across one of 8 `complaint_categories`. | Yes |
| `CLOSED` | Finalized record; includes 88 sub-5-minute self-service closures. | No |

## 4. Reporting Caveats

- Inbound HelpHub volume (`zd_tickets`: 575) exceeds mirrored tickets (`cs_tickets`: 487) by 88 rows due to sub-5-minute self-service filtering.
- Downstream mart tables `fct_cs_tickets` (281 rows) and `int_ticket_sla` (302 rows) only reflect completed loads through 2026-08-20; 2026-08-21 digest numbers rely on `stg_zd_tickets` (356 rows) and raw operational tables.
- Customer financial concessions strictly tie to 316 `refund_requests` ($3,776.00, $11.95 avg) and 316 `goodwill_credits` ($3,197.50, $10.12 avg).
- Customer satisfaction coverage is partial: `zd_satisfaction_ratings` contains 408 ratings against 575 HelpHub inbound sessions.