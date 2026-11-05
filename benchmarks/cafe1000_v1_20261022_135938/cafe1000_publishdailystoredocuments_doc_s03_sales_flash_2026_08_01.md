# Store s03 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Z-Report Release net sales figure extracted after register session closure. |
| Daily Sales Flash | Same-day revenue report aggregated by store from `daily_sales_summary`. |
| Void Count | Total invalidated transactions recorded in `receipt_voids` during a register session. |
| Drawer Reconciliation | End-of-shift cash drawer balance audit record in `register_reconciliations`. |

## Metric Formulas

- **ZREL Net Sales** = SUM(`net_amount`) from `receipts` closed under Z-report; Store s03 is 847.34 (network total across 8 stores is 7,238.93).
- **Void Count** = COUNT(`receipt_voids.id`) grouped by `store_id`; evaluates to 0 for Store s03 on 2026-08-01.
- **Average Ticket** = SUM(`receipts.total_amount`) ÷ COUNT(`receipts.id`); platform average is $9.32 across 793 receipts ($7,389.32 total).
- **Modifier Contribution** = SUM(`receipt_line_modifiers.amount`); 1,338 recorded modifier line items totaling $1,065.90.

## Status Encodings

| Stored value | Meaning | Counts toward sales flash |
| --- | --- | --- |
| `ZREL` | Final register Z-report released net sales total | Yes |
| `ACTIVE` | Open register session in `register_sessions` (18 rows) | Yes |
| `VOID` | Invalidated receipt in `receipt_voids` (16 total rows) | No |
| `RECONCILED` | Balanced drawer count in `register_reconciliations` (18 rows) | Yes |

## Reporting Caveats

- Store s03 records 0 voids, whereas the remaining network contains 16 total rows in `receipt_voids`.
- Flash revenue covers 793 `receipts` ($7,389.32); unclosed sessions omit pending `cash_drawer_counts`.
- Table `refunds` has 0 rows; 14 pending tickets in `refund_requests` ($202.00) do not decrement flash net sales.
- Operating timestamps across all 18 registers and 20 stores align strictly to `America/Los_Angeles` as of 2026-08-01.