# Store s02 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Net sales line amount recognized from completed sales tickets, net of item discounts and taxes. |
| Sales Flash | Rapid intraday/next-day store reporting snapshot derived from `view_daily_sales_flash_summary_*`. |
| Ticket Void | Pre-settlement item cancellation tracked in `receipt_voids` and `pos_voids_raw`. |
| Z-Report | Terminal register close and daily settlement record stored in `pos_s02_z_reports` (27 rows). |

## Bespoke Metric Formulas

- **ZREL Net Sales**: SUM(`zrel_net_sales`) grouped by `store_id`. For Store s02 (`store_id = 2`), flash net sales is exactly $1,418.65.
- **Void Count**: COUNT(`void_count`) per store. Flash report registers 0 voids for Store s02 (0 voids across all 8 flash stores).
- **Flash Group Net Revenue**: SUM(`zrel_net_sales`) across stores 1 through 8 equals $8,815.75 ($1,453.52 + $1,418.65 + $873.50 + $947.49 + $955.50 + $1,043.62 + $1,222.26 + $901.21).

## Status Encodings

| Stored Value | Meaning | Counts Toward Sales Flash |
| --- | --- | --- |
| `ZREL` | Validated revenue transaction lines posting to daily net sales. | Yes |
| `VOID` | Cancelled order or item prior to tender execution; 0 events in flash. | No |
| `REFUND` | Settled return reversal tracked in `refunds` (16 total rows company-wide). | No |

## Reporting Caveats

- `pos_s02_tickets` contains 1,129 rows ($10,724.75 gross) across 2026-08-01 through 2026-08-09; flash queries must filter to the target snapshot date rather than aggregating all POS tables.
- Tender settlements in `pos_s02_tenders` total 1,081 rows ($11,329.02 gross); tender counts diverge from ticket counts due to split tenders and unpaid tickets.
- Zero void count in the flash table (`void_count = 0`) reflects daily snapshot criteria and does not include historical cumulative voids logged in `receipt_voids` (151 rows) or `pos_voids_raw` (131 rows).
- Company-operated store daily sales flash summaries exclude franchise daily sales reports (`franchise_daily_sales_reports`, 108 rows).