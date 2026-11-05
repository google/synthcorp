# Store s07 Operations Review - Week Ending 2026-08-07 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Store Throughput | Total completed guest transactions recorded in `pos_s07_tickets` between 2026-08-01 and 2026-08-07. |
| Net Sales | POS ticket sales excluding tax; company week baseline is $47,685.81 net sales across 5,137 receipts. |
| Labor Hours | Worked duration derived from `time_punches` linked against planned `shift_assignments` (417 total records). |
| Guest Satisfaction | Customer sentiment score logged in `zd_satisfaction_ratings` across 179 customer support tickets. |

## Metrics and Thresholds

- **Daily Ticket Throughput**: COUNT(`ticket_id`) from `pos_s07_tickets`; store s07 volume is 507 tickets (1,093 items, $4,577.00 gross revenue, $9.03 average ticket).
- **Sales Variance**: (SUM(`total_amount`) from `pos_s07_tickets` − store target) ÷ store target; store s07 settlement base is 491 tenders totaling $4,925.26.
- **Labor Hour Variance**: (SUM(`clock_out` − `clock_in`) from `time_punches` − planned hours from `shift_assignments`) ÷ planned hours; network operations track 417 scheduled shifts.
- **Guest Satisfaction Rate**: COUNT(rating = 'good') ÷ COUNT(`id`) from `zd_satisfaction_ratings`; threshold targets 90% across the 126 recorded survey ratings.

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `pos_s07_z_reports` (12) | Daily end-of-day register balancing reports (2026-08-01 to 2026-08-06). | Yes |
| `refund_requests` (98) | Customer refund disputes filed ($1,139.50 gross, $11.63 average). | Yes |
| `goodwill_credits` (98) | Guest appeasement credits granted ($1,037.50 gross, $10.59 average). | Yes |
| `receipt_voids` (106) | Transactions aborted prior to POS tender capture. | No |

## Reporting Caveats

- Store s07 Z-reports only cover 2026-08-01 through 2026-08-06 (12 records); 2026-08-07 terminal batch reconciliation remains open.
- Network week aggregates total 5,137 receipts, $47,685.81 net sales, and $4,056.15 tax collected across all 20 operating stores.
- Store operational timestamps adhere strictly to the America/Los_Angeles time zone.
- Third-party delivery aggregations (`ext_dd_reconciliation_20260805` and `ext_ue_reconciliation_20260805`, 20 rows each) post independently from in-store POS ticket collections.