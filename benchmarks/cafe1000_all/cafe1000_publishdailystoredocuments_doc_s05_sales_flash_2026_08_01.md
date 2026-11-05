# Store s05 Daily Sales Flash Reference

Operational reporting date: 2026-08-01. Simulation timestamp: 2026-08-01 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | POS register-released sales net of discounts and line promotions. |
| Daily Sales Flash | Same-day operational revenue export generated from `view_daily_sales_flash_summary_2026_08_01`. |
| Void Count | Total aborted items or cancelled lines recorded in `receipt_voids`. |
| Register Reconciliation | POS balancing records generated per active terminal session in `register_reconciliations`. |

## Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`receipt_lines.line_amount`) minus promotional adjustments for settled POS receipts; Store 5 threshold evaluated at exactly 846.95.
- **Flash Void Count** = COUNT(`receipt_voids.void_id`) associated with closed register sessions; Store 5 logged 0 voids in the daily flash.
- **Chain Total Flash Net Sales** = SUM(`zrel_net_sales`) across all 8 operating units (Store 1: 1357.58, Store 2: 1030.94, Store 3: 847.34, Store 4: 890.80, Store 5: 846.95, Store 6: 672.99, Store 7: 820.30, Store 8: 772.03).
- **POS Tender Variance** = `receipt_payments.payment_amount` ($7,854.30 across 761 rows) minus `receipts.total_amount` ($7,389.32 across 793 rows), reflecting tip allocations ($1,253.49 in `tip_pools`).

## Status Encodings

| Stored value | Meaning | Counts in ZREL sales |
| --- | --- | --- |
| `ZREL` | Settled register session transaction released to daily summary | Yes |
| `VOID` | Cancelled or voided ticket item (16 total rows in `receipt_voids`) | No |
| `REFUND` | Customer return transaction (0 rows in `refunds`) | No |

## Reporting Caveats

- Store 5 void count reflects 0 in flash reporting, but 16 chain-wide voids exist in `receipt_voids` that must be queried at line detail.
- Flash sales cover retail POS only; exclude 11 wholesale invoices ($3,300.00) and 25 web orders ($1,242.00).
- All 18 registers across 8 operating stores operate in the `America/Los_Angeles` time zone.
- Register session counts reflect 18 reconciliation rows in `register_reconciliations` matching 18 `cash_drawer_counts`.