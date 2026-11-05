# Store Daily Sales Flash: Store s03 Reference Note

Operational snapshot and daily sales flash metrics derived from POS register reconciliations and daily sales summary tables through 2026-08-21 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Flash Sales | Preliminary daily gross sales before final end-of-day register balancing. |
| Z-Report (`pos_z_reports`) | End-of-day financial register reset report capturing net sales and void sums. |
| ZREL Net Sales | Net realized revenue after item discounts, excluding tax and voided lines. |
| Void Count | Total count of voided line items or transactions posted to `receipt_voids` / `pos_voids_raw`. |

## Metric Formulas & Thresholds

- **ZREL Net Sales** = SUM(`pos_ticket_items_raw.line_total`) − SUM(`pos_discounts_raw.discount_amount`) for status `ZREL`.
- **Store s03 Flash Sales**: Stored flash net revenue is $984.92 across 0 voids (`void_count = 0`).
- **Store Comparison Target**: Flash net sales across network range from $885.26 (Store 7) to $1,841.07 (Store 2); Store s03 is at $984.92.
- **Lifetime Store s03 POS Volume**: `pos_s03_tickets` = 1,634 tickets, gross ticket sum = $17,823.30, 4,075 ticket items, and 1,573 tender records ($18,907.19).

## Status Encodings

| Stored Value | Meaning | Counts in ZREL Net Sales |
| --- | --- | --- |
| `ZREL` | Finalized revenue line item released from POS register session. | Yes |
| `VOID` | Cancelled line or ticket recorded in `receipt_voids` (316 total rows). | No |
| `REFUND` | Settled return recorded in `refunds` (40 rows, gross $264.00). | No |

## Multi-Store Flash Baseline

| Store ID | ZREL Net Sales ($) | Void Count |
| --- | --- | --- |
| 1 | 1,728.79 | 0 |
| 2 | 1,841.07 | 0 |
| 3 (Store s03) | 984.92 | 0 |
| 4 | 1,041.50 | 0 |
| 5 | 1,299.16 | 0 |
| 6 | 1,198.36 | 0 |
| 7 | 885.26 | 0 |
| 8 | 1,244.52 | 0 |

## Reporting Caveats

- Flash summary views `view_daily_sales_flash_summary_YYYY_MM_DD` maintain exactly 8 rows per daily partition (one row per store).
- Store s03 Z-reports (`pos_s03_z_reports`) log 40 closed sessions between 2026-08-01 and 2026-08-20.
- Daily flash reports exclude wholesale invoice totals (`wholesale_invoices`, 197 rows, $59,100.00) and delivery partner payouts.