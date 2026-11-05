# Customer Complaint Resolution & Service Recovery Reference

## Terminology

| Term | Definition |
| --- | --- |
| CS Ticket | Logged customer service incident in `cs_tickets` (453 rows) or raw source `zd_tickets` (535 rows). |
| Refund Request | Customer care compensation logged in `refund_requests` (294 rows, $3,497.00 total). |
| Goodwill Credit | Store-level recovery voucher logged in `goodwill_credits` (294 rows, $2,947.50 total). |
| Register Refund | Point-of-sale store return recorded in `refunds` (40 rows, $264.00 total, $6.60 average). |

## Bespoke Metrics & Thresholds

- **Mean Refund Request Amount** = SUM(`amount`) ÷ COUNT(`request_id`) in `refund_requests`; evaluates to $11.89 against the standard $12.00 service recovery threshold.
- **Mean Goodwill Credit** = SUM(`amount`) ÷ COUNT(`credit_id`) in `goodwill_credits`; benchmark baseline is $10.03.
- **Ticket Escalation Ratio** = COUNT(`escalation_id`) ÷ COUNT(`ticket_id`) linking `cs_escalations` (453 rows) to `cs_tickets` (453 rows); exactly 1.00 across all 26 company stores.
- **Daily CS SLA Tracking Count** = COUNT(`ticket_id`) in `rpt_cs_sla_daily` across 11 daily summaries (operational window: 2026-08-08 to 2026-08-19).

## Status Encodings & Recovery Entities

| Stored entity / category | Meaning | Included in recovery |
| --- | --- | --- |
| `complaint_categories` | 8 root cause categories used for triage classification. | Yes |
| `refund_requests` | 294 claims totaling $3,497.00 processed across stores. | Yes |
| `goodwill_credits` | 294 store recovery credits issued totaling $2,947.50. | Yes |
| `refunds` | 40 store register transaction returns totaling $264.00. | Yes |

## Reporting Caveats

- As of simulation timestamp 2026-08-20 11:00:00, `zd_tickets` spans 2026-08-01 08:36:54 through 2026-08-20 10:58:57, but warehouse mart `fct_cs_tickets` covers only 2026-08-08 to 2026-08-19 (252 rows).
- Schema table `cs_satisfaction_ratings` has 0 rows; satisfaction metrics must be queried directly from `zd_satisfaction_ratings` (380 rows) or `stg_zd_satisfaction_ratings` (202 rows).
- All 453 records in `cs_tickets` pair with `cs_escalations` (453 rows), indicating 100% escalation capture for store recovery.
- POS register refunds (`refunds`, 40 rows) are independent of support desk refund requests (`refund_requests`, 294 rows); joining without deduplication inflates recovery totals.