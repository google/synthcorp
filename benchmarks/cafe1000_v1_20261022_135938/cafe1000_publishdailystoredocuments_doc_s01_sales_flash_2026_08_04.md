# Store Sales Flash & Register Reconciliations Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | POS Z-report daily register release and net sales flash extract |
| Daily Sales Flash | Preliminary store revenue rollup from POS Z-reports across stores 1 through 8 |
| Register Reconciliation | Tender and drawer balancing record per register session (`register_reconciliations`) |

## Metric Formulas & Thresholds

- **ZREL Net Sales** = SUM(`net_sales`) from `pos_z_reports` per store (Store 1: $1,079.17; Store 2: $1,013.13; Store 3: $548.83; Store 4: $757.80; Store 5: $827.38; Store 6: $821.73; Store 7: $801.35; Store 8: $681.91).
- **Void Count** = COUNT(`receipt_voids.void_id`) or COUNT(`pos_voids_raw.ticket_id`); evaluates to 0 across stores 1 through 8 in daily flash views.
- **Tender Variance** = SUM(`actual_amount` - `expected_amount`) across `register_reconciliations` (72 reconciliation records logged).

## Status Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Released register end-of-day summary in POS export | Yes |
| `RECONCILED` | Balanced session audit in `register_reconciliations` | Yes |
| `VOID` | Cancelled transaction recorded in `receipt_voids` (60 rows total) | No |

## Reporting Caveats

- Daily sales flash summary views (`view_daily_sales_flash_summary_*`) cover dates 2026-08-01 through 2026-08-04 with 8 store records per daily view.
- Store 1 has 389 tickets ($3,714.03 gross revenue) and 9 Z-reports in `pos_s01_z_reports` between 2026-08-01 and 2026-08-03.
- System voids include 60 rows in `receipt_voids` and 41 rows in `pos_voids_raw`, but void counts for stores 1 through 8 equal 0 in flash extracts.
- Operating timestamps and business day schedules evaluate strictly under `America/Los_Angeles`.