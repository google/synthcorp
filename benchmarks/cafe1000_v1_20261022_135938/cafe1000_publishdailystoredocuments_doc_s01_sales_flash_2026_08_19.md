# Store Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Realized register net sales from POS Z-reports, net of discounts and taxes. |
| Void Count | Total count of voided line items or tickets cancelled before drawer close. |
| Daily Sales Flash | Daily preliminary revenue and operational summary prior to GL reconciliation. |
| Z-Report | Final end-of-day register balance report (`pos_z_reports`). |

## Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`pos_ticket_items_raw.price`) - SUM(`pos_discounts_raw.amount`) for settled tickets, reported directly via `zrel_net_sales` (Store 1: $1,512.43).
- **Total Void Count** = COUNT(`receipt_voids.id`) per store-day; target threshold is 0 (all 8 flash stores recorded `void_count = 0`).
- **Register Discrepancy** = ABS(SUM(`pos_s01_tenders.amount`) - SUM(`pos_s01_tickets.total_amount`)); variance threshold is > $0.00 requiring manual audit against `register_reconciliations` (342 rows total).

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Realized closed revenue via register Z-report | Yes |
| `VOID` | Cancelled prior to tender finalization (`receipt_voids`: 286 rows) | No |
| `REFUND` | Settled sale reversed post-close (`refunds`: 32 rows, $168.00) | No |

## Reporting Caveats

- Flash reporting reflects store snapshots: Store 1 ($1,512.43), Store 2 ($1,437.13), Store 3 ($954.04), Store 4 ($894.99), Store 5 ($1,130.53), Store 6 ($1,147.75), Store 7 ($1,017.34), and Store 8 ($1,136.80).
- POS history for Store s01 accumulates 2,321 tickets ($24,946.16 gross), 2,250 tenders ($26,579.83), and 54 Z-reports spanning 2026-08-01 through 2026-08-18.
- The 0 void count in the daily flash represents unvoided daily sessions; enterprise-wide historical voids total 286 in `receipt_voids` and 253 in `pos_voids_raw`.
- Final audit requires matching all 342 `register_sessions` against 342 `cash_drawer_counts` and 342 `register_reconciliations`.