# Store s01 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Register-closed net sales revenue excluding voids, taxes, and customer returns. |
| Flash Void Count | Total voided transaction records logged during operating hours before daily close. |
| Z-Report | Final end-of-day register batch settlement snapshot stored in `pos_s01_z_reports`. |

## Metric Formulas and Thresholds

- **ZREL Net Sales** = `SUM(pos_s01_tickets.net_amount)` where status indicates finalized transaction; evaluates to 1,984.69 for store 1 in daily flash summary views.
- **Void Count** = `COUNT(pos_voids_raw.void_id)` filtered by `store_id = 1`; evaluates to 0 for store 1 in the daily flash extract.
- **Tender Variance** = `SUM(pos_s01_tenders.amount)` − `SUM(pos_s01_tickets.total_amount)`; audited against `register_reconciliations` (468 rows platform-wide).

## Status Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Validated completed sale released for flash revenue reporting | Yes |
| `VOID` | Cancelled ticket before settlement logged in `receipt_voids` | No |
| `REFUND` | Post-tender reversal tracked in `refunds` (48 rows, $352.00) | No |

## Reporting Caveats

- Store 1 daily flash reflects `zrel_net_sales = 1984.69` and `void_count = 0` within `view_daily_sales_flash_summary_2026_08_26` (8 stores reporting).
- Historical store 1 registers hold 3,216 `pos_s01_tickets` ($37,139.19) and 75 `pos_s01_z_reports` spanning 2026-08-01 to 2026-08-25.
- Store 1 gross tenders in `pos_s01_tenders` total $39,576.98 across 3,125 rows; discrepancy with ticket volume stems from uncollected or multi-tender tickets.
- System-wide void tables contain 348 rows in `pos_voids_raw` and 386 rows in `receipt_voids`, but store 1 flash contains zero voids for the reporting period.