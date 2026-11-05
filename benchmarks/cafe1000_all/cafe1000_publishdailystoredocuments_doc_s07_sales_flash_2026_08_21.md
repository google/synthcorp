# Store s07 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Z-Report Release net sales figure extracted during end-of-day register closure reconciliation. |
| Sales Flash | Daily preliminary revenue reporting generated prior to final general ledger posting. |
| Void Count | Total count of transactions cancelled before tender completion or release. |
| Register Reconciliation | Balancing of register drawer totals against system transaction records in `register_reconciliations`. |

## Metric Formulas

- **ZREL Net Sales** = SUM(`zrel_net_sales`) per store from flash summary views; Store 7 (`store_id = 7`) posts $885.26.
- **Store Flash Void Count** = SUM(`void_count`) per store; Store 7 posts 0 voids against the 316 total `receipt_voids` across the estate.
- **Store Ticket Average** = SUM(`gross_amount`) ÷ COUNT(`ticket_id`) from `pos_s07_tickets`; Store 7 cumulative gross is $18,233.88 over 1,688 tickets ($10.80 average ticket).
- **Z-Report Settlement Gross** = SUM(`gross_amount`) across `pos_s07_tenders`; Store 7 cumulative tenders total $19,409.19 across 1,628 tender rows.

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Released register session net sales. | Yes |
| `VOID` | Cancelled line or ticket recorded in `receipt_voids` (316 rows) or `pos_voids_raw` (283 rows). | No |
| `REFUND` | Settled return posted to `refunds` (40 rows, $264.00 total). | No |
| `RECON` | Reconciled register session in `register_reconciliations` (378 rows). | Yes |

## Reporting Caveats

- Flash figures reflect snapshot views (`view_daily_sales_flash_summary_*`) through simulation timestamp 2026-08-21 15:30:00.
- Store 7 daily flash reports $885.26 in `zrel_net_sales` with 0 voids; across all 8 flash stores, total reported void count is 0.
- Store 7 POS tickets (`pos_s07_tickets`, 1,688 rows) and line items (`pos_s07_ticket_items`, 4,141 rows) span through 2026-08-20; do not combine unclosed 2026-08-21 sessions into closed flash batches.
- Register closure reconciliations cover 40 Z-reports for Store 7 (`pos_s07_z_reports`) across the operational period 2026-08-01 to 2026-08-20.