# Store s06 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net reconciled sales finalized by register daily closing reports, excluding voids and tax. |
| Daily Sales Flash | Rapid intraday/closing flash snapshot across operating units from `view_daily_sales_flash_summary_*`. |
| Void Count | Total line or ticket cancellations prior to payment recorded in `receipt_voids` or `pos_voids_raw`. |
| Z-Report | End-of-day register terminal reconciliation journal stored in `pos_s06_z_reports`. |

## Bespoke Metrics

- **Store Flash Net Sales** = `zrel_net_sales` from `view_daily_sales_flash_summary_2026_08_17`; Store 6 evaluates to $1,090.38.
- **Network Flash Net Sales** = SUM(`zrel_net_sales`) across stores 1–8; totals $8,965.83 ($1,674.65, $1,654.05, $942.37, $791.32, $792.51, $1,090.38, $1,023.71, $996.84).
- **Flash Void Count** = SUM(`void_count`) from flash summary views; currently evaluated at 0 for Store 6 and all 8 reporting units.
- **POS Ticket Average** = SUM(`gross_amount`) ÷ COUNT(`ticket_id`) in `pos_s06_tickets`; Store 6 baseline sits at $10.64 (1,341 tickets, $14,262.60).

## Status Encodings

| Stored value | Meaning | Counts toward flash |
| --- | --- | --- |
| `ZREL` | Reconciled Z-report register sales figure. | Yes |
| `VOID` | Cancelled line or ticket (`receipt_voids` = 255 rows, `pos_voids_raw` = 223 rows). | No |
| `REFUND` | Settled return transaction (`refunds` = 32 rows, $168.00 gross). | No |
| `OPEN` | Unclosed POS shift session in `register_sessions`. | No |

## Reporting Caveats

- Daily flash views (`view_daily_sales_flash_summary_*`) cover exactly 8 store entities per date across the window `2026_08_01` to `2026_08_17`.
- Store 6 operational records contain 32 rows in `pos_s06_z_reports` spanning 2026-08-01 through 2026-08-16.
- In Store 6 POS tables, total tickets gross ($14,262.60 across 1,341 tickets) differs from settled tenders ($15,159.67 across 1,295 tenders) due to tips, fees, and tax.
- Flash void counts read 0 in current flash summaries despite 255 cumulative system voids logged in `receipt_voids`.