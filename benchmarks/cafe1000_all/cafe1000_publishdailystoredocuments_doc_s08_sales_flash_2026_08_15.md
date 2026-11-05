# Store s08 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue extracted from closed register Z-reports (`pos_z_reports.net_sales` or flash summaries), net of discounts and post-void transactions. |
| Daily Sales Flash | Daily preliminary revenue extract across reporting units prior to general ledger posting (`view_daily_sales_flash_summary_*`). |
| Register Reconciliation | Balancing session verifying physical cash and terminal electronic tenders against register audit journals (`register_reconciliations`). |

## Bespoke Metric Formulas & Thresholds

- **ZREL Net Sales** = SUM(`zrel_net_sales`) grouped by `store_id`; Store 8 logs $1,159.27, while Store 1 logs $1,673.49, Store 2 logs $1,556.20, Store 3 logs $893.78, Store 4 logs $900.88, Store 5 logs $863.72, Store 6 logs $1,089.51, and Store 7 logs $464.78.
- **Void Count** = COUNT(`void_id`) from `receipt_voids` / `pos_voids_raw`; all 8 reporting stores evaluate to `void_count = 0` in daily flash summaries.
- **Tender Variance** = SUM(`pos_s08_tenders.amount`) − SUM(`pos_s08_tickets.total_amount`); Store 8 cumulative baseline reflects $13,621.68 across 1,200 tender rows against $12,773.22 across 1,244 ticket rows.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released register closure report; validated daily gross/net sales | Yes |
| `RECONCILED` | Balanced register drawer count in `register_reconciliations` (270 rows) | Yes |
| `VOID` | Cancelled line or ticket event logged in `pos_voids_raw` (198 rows) | No |
| `REFUND` | Reversal line entry tracked in `refunds` (24 rows, $104.00 total) | No |

## Reporting Caveats

- Flash reporting network total equals $8,601.71 across 8 stores; each store reports `void_count = 0` despite 225 enterprise `receipt_voids`.
- Store 8 transaction history reflects 28 `pos_s08_z_reports` and 2,962 ticket items across the active operational window (2026-08-01 through 2026-08-14).
- Register drawer reconciliations across all locations tally exactly 270 `register_sessions` and 270 `cash_drawer_counts`.
- POS sync failures (`pos_sync_errors`: 7 rows) exclude failed register payload transmissions from same-day flash reporting tables.