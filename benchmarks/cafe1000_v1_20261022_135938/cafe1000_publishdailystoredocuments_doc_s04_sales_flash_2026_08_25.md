# Store s04 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net POS revenue finalized and released upon register Z-report closure. |
| Void Count | Total count of voided line items or aborted tickets prior to payment. |
| Daily Sales Flash | Unaudited intraday/day-close summary across 8 operational stores. |
| Z-Report | POS end-of-day register balancing report (`pos_s04_z_reports`). |

## Metric Formulas & Thresholds

- **ZREL Net Sales** = SUM(`net_amount`) for tickets under Z-report release; Store 4 flash figure is 1274.47 (estate store total: Store 1: 1617.31, Store 2: 1756.16, Store 3: 1125.74, Store 4: 1274.47, Store 5: 1181.91, Store 6: 1117.64, Store 7: 1145.89, Store 8: 861.49).
- **Void Count** = COUNT(`pos_voids_raw.void_id`); Store 4 flash count is 0.
- **Average Ticket Value** = SUM(`pos_s04_tickets.total_amount`) ÷ COUNT(`ticket_id`); Store 4 cumulative average is $11.32 across 1,999 tickets ($22,629.96 gross).
- **Tender Reconciliation** = SUM(`pos_s04_tenders.amount`); Store 4 cumulative settlement is $23,928.44 across 1,914 tender rows mapped to 48 Z-reports.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Z-Report Released daily net sales transaction | Yes |
| `VOID` | Cancelled line item or transaction prior to settlement | No |
| `REFUND` | Settled transaction reversal (48 chain rows, $352.00 total) | No |

## Reporting Caveats

- Store 4 flash reports 0 voids and 1274.47 ZREL net sales, but chain POS logs record 334 rows in `pos_voids_raw` and 372 in `receipt_voids` that reconcile outside the flash view.
- Store 4 item detail accounts for 5,150 rows in `pos_s04_ticket_items` totaling $23,305.30 gross, which exceeds raw ticket totals due to discounts.
- All views named `view_daily_sales_flash_summary_YYYY_MM_DD` (2026-08-01 through 2026-08-25) contain exactly 8 rows covering store IDs 1 through 8.
- Register drawer reconciliation spans 450 rows in `register_reconciliations` across all stores; do not treat daily sales flash tables as general ledger closed balances.