# Store s08 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net recognized sales finalized on register Z-reports after promotional discounts. |
| Void Count | Total line or ticket cancellations logged in `receipt_voids` / `pos_voids_raw`. |
| Sales Flash | Daily automated revenue rollup across stores 1–8 in `view_daily_sales_flash_summary_*`. |
| Register Reconciliation | Session-end balancing of drawer cash counts against POS tenders (`register_reconciliations`). |

## Metric Formulas and Thresholds

- **Store ZREL Net Sales** = SUM(`zrel_net_sales`) from daily flash views; Store 8 flash baseline is $1,073.03 (network sum across stores 1–8 is $8,573.59).
- **Session Void Count** = COUNT(`void_count`) from `receipt_voids`; flash benchmark is 0 for Store 8.
- **Gross Ticket Value** = SUM(`pos_s08_tickets.gross_amount`); Store 8 totals $9,614.75 across 972 tickets (average ticket $9.89).
- **Tender Collection Total** = SUM(`pos_s08_tenders.amount`); Store 8 totals $10,278.82 across 941 records (average tender $10.92).

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Register daily closure approved and released for financial flash reporting. | Yes |
| `VOID` | Transaction cancelled prior to tender finalization (181 database rows in `receipt_voids`). | No |
| `ACTIVE_L2` | Active store operational tier configured for primary POS polling. | Yes |

## Reporting Caveats

- Flash summary views cover stores 1 through 8 (`store_id` 8: $1,073.03 net sales, 0 voids); do not use unaggregated POS lines for flash reporting.
- `pos_s08_z_reports` contains 22 records spanning 2026-08-01 to 2026-08-11; each operating day requires exactly 2 register closures.
- Discrepancy between `pos_s08_tickets` (972 rows, $9,614.75) and `pos_s08_tenders` (941 rows, $10,278.82) reflects tip additions and split-tender flows.
- Unreconciled drawer sessions (`register_reconciliations`, 216 total system rows) must be validated before locking daily flash figures.