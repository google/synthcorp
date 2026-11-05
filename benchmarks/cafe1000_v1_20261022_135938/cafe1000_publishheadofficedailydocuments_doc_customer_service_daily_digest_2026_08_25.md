# Customer Service Daily Digest — 2026-08-25 16:00:00

Digest comparing HelpHub inbound volume (`zd_tickets`: 683 rows) against mirrored operational tickets (`cs_tickets`: 579 rows, `fct_cs_tickets`: 380 rows).

## 1. Terminology

| Term | Definition |
| --- | --- |
| HelpHub Ticket | Source conversation row in `zd_tickets` (683 total, 2026-08-01 to 2026-08-25). |
| Mirrored Ticket | Internal mirrored record in `cs_tickets` (579 rows) across 6 `cs_agents`. |
| Sub-5-Min Deflection | Tickets resolved via self-service within 5 minutes of creation; excluded from SLA tracking. |
| Escalation | Row in `cs_escalations` (579 rows) mapping agent review tiers. |

## 2. Bespoke Metrics & Targets

- **Mirroring Rate** = COUNT(`cs_tickets.ticket_id`) ÷ COUNT(`zd_tickets.id`). Currently 579 ÷ 683 (84.8%).
- **First-Response Minutes** = AVG(DATEDIFF('minute', `created_at`, `first_responded_at`)) from `int_ticket_sla`. Target ≤ 15.0 minutes.
- **SLA Breach Threshold** = Flagged where first response exceeds target in `rpt_cs_sla_daily` (16 daily summary rows, 2026-08-08 to 2026-08-24).
- **Goodwill Recovery Ratio** = SUM(`goodwill_credits.amount`) ÷ SUM(`refund_requests.amount`). Stored amounts: $3,790.00 ÷ $4,601.00 (376 requests each, 82.4% ratio).

## 3. Ticket Status & Category Encodings

| Stored Value | Meaning | Counts toward SLA |
| --- | --- | --- |
| `closed_self_service` | Sub-5-minute automated deflection; filtered from operational cs_tickets. | No |
| `cs_tickets` (Active) | Escalated or agent-handled customer case (579 rows). | Yes |
| `fct_cs_tickets` | Warehouse modeled ticket grain (380 rows, window 20260808 to 20260824). | Yes |
| `complaint_categories` | 8 defined complaint classification categories across channels. | Yes |

## 4. Reporting Caveats

- Out of 683 source `zd_tickets`, 104 tickets closed in under 5 minutes without agent intervention and do not ingest into `cs_tickets` (579 rows).
- Operational warehouse model `fct_cs_tickets` covers 380 rows exclusively between 2026-08-08 and 2026-08-24.
- Stored customer ratings in `zd_satisfaction_ratings` contain 484 rows (`stg_zd_satisfaction_ratings` contains 307 rows), while `cs_satisfaction_ratings` has 0 rows.
- Refund concessions are tracked separately: 376 `refund_requests` ($4,601.00) paired with 376 `goodwill_credits` ($3,790.00).