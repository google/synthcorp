# Store s06 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Register net revenue released and reconciled via daily POS Z-report batching. |
| Daily Sales Flash | Intra-day and day-close preliminary sales snapshot across operating units. |
| Void Count | Sum of transaction voids recorded in `receipt_voids` and `pos_voids_raw`. |

## 2. Bespoke Metric Formulas and Thresholds

- **Flash Net Sales** = `SUM(zrel_net_sales)` filtered by `store_id`; Store 6 evaluates to $753.02 for the flash reporting date.
- **Void Metric** = `SUM(void_count)` grouped by `store_id`; Store 6 reports exactly 0 voids.
- **Store Ticket Average** = `SUM(gross_amount)` ÷ `COUNT(ticket_id)` from `pos_s06_tickets` ($4,179.98 ÷ 465 tickets = $8.99 average).
- **Register Tender Capture** = `SUM(amount)` from `pos_s06_tenders` ($4,430.68 across 447 tender transactions).

## 3. Status Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Z-Report Released: finalized register batch reconciled to daily summary | Yes |
| `VOID` | Voided transaction ticket from `receipt_voids` (106 global rows) | No |
| `OPEN` | Unsettled register session in `register_sessions` pending reconciliation | No |

## 4. Reporting Caveats

- Daily flash views (`view_daily_sales_flash_summary_2026_08_01` to `2026_08_07`) consistently track 8 active store records (Store 1: $1,197.95; Store 2: $1,242.65; Store 3: $721.79; Store 4: $817.99; Store 5: $729.47; Store 6: $753.02; Store 7: $699.58; Store 8: $1,085.01; all void counts = 0).
- Store 6 cumulative raw data contains 465 tickets, 999 ticket items ($4,326.25), and 12 distinct Z-reports in `pos_s06_z_reports`.
- Global simulation reconciliation tracks 126 `register_reconciliations` and 126 `cash_drawer_counts` covering 2026-08-01 through 2026-08-07.
- POS export sync errors are isolated to 2 records in `pos_sync_errors`; check error logs if flash ZREL diverges from tender batches.