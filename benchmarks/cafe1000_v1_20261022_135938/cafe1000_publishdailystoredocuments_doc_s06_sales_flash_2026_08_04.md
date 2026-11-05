# Store s06 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Reconciled register sales flash extracted from daily register z-reports and flash summary views. |
| Total Void Count | Quantity of voided line items or transactions logged in `pos_voids_raw` and `receipt_voids`. |
| Register Session | Shift drawer event tracked in `register_sessions` and balanced in `register_reconciliations`. |

## Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from `view_daily_sales_flash_summary_2026_08_04`; Store 6 (s06) evaluated at $821.73 against network store values ranging from $548.83 (s03) to $1,079.17 (s01).
- **Total Void Count** = COUNT(`void_id`) from `pos_voids_raw` or `receipt_voids`; flash threshold for 2026-08-04 is 0 voids across all 8 monitored stores.
- **Reconciliation Balance** = SUM(`actual_amount`) − SUM(`expected_amount`) across `register_reconciliations` (72 total records, 2026-08-01 to 2026-08-04).
- **Z-Report Gross Revenue** = SUM(`gross_sales`) from `pos_z_reports` ($20,349.58 across 49 reports, averaging $415.30).

## Status and Record Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Reconciled register closing net sales summary | Yes |
| `OPEN` | Active register session lacking final drawer drop | No |
| `VOID` | Cancelled line or ticket recorded in void logs | No |
| `REFUND` | Reversal of processed ticket (8 rows, $24.00 gross) | No |

## Reporting Caveats

- Store s06 reports $821.73 ZREL net sales and 0 voids in the 2026-08-04 flash, distinct from its multi-day total in `pos_s06_tickets` (245 tickets, $2,104.96 gross).
- All 8 stores in the 2026-08-04 flash summary report exactly 0 voids, even though the database contains 60 historical `receipt_voids` and 41 `pos_voids_raw`.
- `pos_z_reports` contain 49 records spanning 2026-08-01 through 2026-08-03; 2026-08-04 flash metrics draw from open intra-day reconciliation tables.
- Franchise reporting tables (`franchise_daily_sales_reports`, 36 records, $2,024.00) exclude company-operated retail stores s01–s08.