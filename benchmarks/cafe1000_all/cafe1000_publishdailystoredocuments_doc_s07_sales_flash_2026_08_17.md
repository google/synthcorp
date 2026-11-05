# Store s07 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| Daily Sales Flash | Rollup reporting intraday or closed-day revenue from register sessions and POS summaries. |
| ZREL Net Sales | Net sales released and validated against register POS Z-reports, net of voids and item discounts. |
| Void Count | Total tally of cancelled tickets or lines recorded in `receipt_voids` and `pos_voids_raw`. |
| Register Reconciliation | Daily settlement matching drawer cash counts against POS tenders across 306 recorded sessions. |

## Bespoke Metrics

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from `view_daily_sales_flash_summary_*`; Store 7 reports $1,023.71 (Store 1: $1,674.65, Store 2: $1,654.05, Store 3: $942.37, Store 4: $791.32, Store 5: $792.51, Store 6: $1,090.38, Store 8: $996.84).
- **Total Void Count** = COUNT(`receipt_void_id`) from `receipt_voids`; flash records evaluate to 0 voids across all 8 stores in the daily summary.
- **Register Cash Variance** = SUM(`actual_amount`) − SUM(`expected_amount`) from `register_reconciliations`; network variance threshold alert triggers if not equal to $0.00 (`int_cash_variances` records -$15.00 across 162 rows).
- **Tender Coverage Ratio** = SUM(`pos_s07_tenders.amount`) ÷ SUM(`pos_s07_tickets.total_amount`); Store s07 totals $15,023.26 across 1,291 tenders against $14,135.61 across 1,340 tickets.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Register shift released and reconciled via Z-report (270 POS Z-reports system-wide). | Yes |
| `VOID` | Cancelled line or ticket in `receipt_voids` (255 rows) and `pos_voids_raw` (223 rows). | No |
| `REFUND` | Settled return transaction logged in `refunds` (32 rows, $168.00 total). | No |
| `OPEN` | Active shift in `register_sessions` prior to drawer close and reconciliation. | No |

## Reporting Caveats

- Store s07 has 32 Z-reports in `pos_s07_z_reports` covering 2026-08-01 through 2026-08-16 (2 closed sessions per day).
- Flash views report 0 voids per store despite 255 table-level `receipt_voids`, indicating line-level voids do not populate flash header void counts.
- Store s07 gross ticket items count is 3,230 items totaling $14,545.50 across 1,340 tickets (average ticket $10.55).
- Any register session open as of the 2026-08-17 15:30:00 timestamp is excluded from completed ZREL reconciliation summaries.