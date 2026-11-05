# Store s06 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue derived from daily register Z-report reconciliations, excluding sales tax and non-revenue tenders. |
| Flash Void Count | Voided line items or transactions recorded in register sessions for the flash reporting date. |
| Flash Reconciliation | Comparison between register terminal tenders and audited `pos_z_reports` totals. |

## Bespoke Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`zrel_net_sales`) in `view_daily_sales_flash_summary_2026_08_08`; Store 6 posts $1,026.01 (store network range: $898.98 to $1,610.35).
- **Void Count** = SUM(`void_count`) from register session flash views; Store 6 evaluates to 0 voids on 2026-08-08.
- **Ticket Gross Variance** = SUM(`pos_s06_tenders.amount`) − SUM(`pos_s06_tickets.total_amount`); for Store 6, tenders sum to $5,247.74 (528 rows) vs tickets of $4,936.15 (548 rows).
- **Item Level Line Margin Base** = SUM(`price`) across `pos_s06_ticket_items` (1,178 rows totaling $5,096.00).

## Status and Category Encodings

| Stored value | Meaning | Counts toward flash net sales |
| --- | --- | --- |
| `ZREL` | Validated daily Z-report reconciliation sales record. | Yes |
| `VOID` | Cancelled line or ticket recorded in `receipt_voids` (122 rows). | No |
| `REFUND` | Settled transaction reversal recorded in `refunds` (16 rows, $72.00). | No |

## Reporting Caveats

- Store 6 daily flash reports $1,026.01 with 0 voids for date 2026-08-08 across 8 reported operational stores.
- Table `pos_s06_z_reports` contains 14 rows covering 2026-08-01 through 2026-08-07; 2026-08-08 data remains in flash staging views.
- Network-wide flash on 2026-08-08 records 0 voids for all stores 1–8, while historical system voids populate `pos_voids_raw` (101 rows) and `receipt_voids` (122 rows).
- Timestamp cut-off for the operational environment is 2026-08-08 15:30:00 in timezone `America/Los_Angeles`.