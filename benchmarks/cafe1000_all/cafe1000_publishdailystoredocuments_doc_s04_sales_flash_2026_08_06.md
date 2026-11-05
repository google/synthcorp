# Store s04 Daily Sales Flash Reference

Operational revenue flash and register reconciliations for corporate and franchise stores covering 2026-08-01 through 2026-08-06.

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales derived from finalized POS Z-reports (`pos_z_reports` / register closures). |
| Total Void Count | Count of voided line items or transactions recorded during business operations. |
| Register Reconciliation | Day-end audit matching cash drawer physical count against recorded POS tenders (`register_reconciliations`). |
| POS Flash Batch | Incremental transaction staging batches from registers (`pos_export_batches`). |

## Bespoke Metric Formulas

- **Flash Net Revenue** = SUM(`zrel_net_sales`) across reporting stores from POS Z-reports.
- **Store s04 Flash Total** = Stored `zrel_net_sales` = $860.96 for `store_id = 4` with `void_count = 0`.
- **Register Discrepancy** = `cash_drawer_counts.counted_amount` − `pos_z_reports.total_cash_expected`.
- **Store Ticket Average** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from POS tables (Store s04 ran 409 tickets at $9.89 average, grossing $4,046.97).

## Store Flash Metrics (2026-08-01 Reporting Window)

| Store ID | Stored ZREL Net Sales | Void Count | Included in Flash |
| --- | --- | --- | --- |
| `1` | $1,327.84 | 0 | Yes |
| `2` | $1,048.90 | 0 | Yes |
| `3` | $663.27 | 0 | Yes |
| `4` (s04) | $860.96 | 0 | Yes |
| `5` | $796.30 | 0 | Yes |
| `6` | $582.89 | 0 | Yes |
| `7` | $744.50 | 0 | Yes |
| `8` | $655.06 | 0 | Yes |

## Reporting Caveats

- `pos_s04_tickets` has 409 rows, 961 ticket items ($4,162.25 gross), 384 tenders ($4,258.14), and 10 Z-reports across the full operating period.
- Table `receipt_voids` contains 90 rows globally, but daily sales flash summary views report `void_count = 0` for all 8 listed primary store locations.
- Two sync errors exist in `pos_sync_errors`; unbatched register sessions do not post to `daily_sales_summary`.
- Do not reconcile franchise stores (f01–f12, 60 sales reports total) against corporate register tables (`pos_s01`–`pos_s08`).