# Store s07 Operations Review - Week Ending 2026-08-14 18:00:00

Store s07 operations review covering weekly performance, throughput, labor, and sales variance as of 2026-08-14 17:00:00.

## Terminology

| Term | Definition |
| --- | --- |
| Daily Throughput | Completed receipt count from `receipts` or POS tickets processed in register sessions. |
| Net Sales | Revenue excluding tax; aggregated in `weekly_store_sales_summary.net_sales`. |
| Sales Variance | Difference between current week and prior week net sales. |
| Labor Hours | Total clocked operational shift duration logged in `fct_time_punches` / `int_labor_hours`. |

## Metrics & Formulas

- **Weekly Sales Variance ($)** = Current week net sales − prior week net sales: reads `net_sales` ($60,665.80 − $47,685.81 = +$12,979.99).
- **Weekly Sales Variance (%)** = (Current `net_sales` − prior `net_sales`) / prior `net_sales` ($12,979.99 / $47,685.81 = +27.22%).
- **Average Receipt Value** = `net_sales` ÷ `receipt_count`: current week evaluated at $11.84 ($60,665.80 / 5,124), prior week at $9.28 ($47,685.81 / 5,137).
- **Tax Rate Realization** = `tax_collected` ÷ `net_sales`: current week evaluated at 8.50% ($5,157.82 / $60,665.80), prior week at 8.51% ($4,056.15 / $47,685.81).
- **Daily POS Throughput (Store s07)** = Evaluated from 1,095 total raw POS tickets (`pos_s07_tickets`) generating $11,360.57 gross revenue.

## Status Encodings

| Stored Value | Meaning | Counts in Sales Flash |
| --- | --- | --- |
| `COMPLETED` | Successfully settled transaction in `pos_s07_tickets` / `fct_receipts`. | Yes |
| `VOID` | Cancelled line or order in `pos_voids_raw` / `receipt_voids`. | No |
| `REFUND` | Reversal of tender in `refunds` / `receipt_payments`. | No |
| `ZREL` | Loyalty status code tracked in daily view summaries. | Yes |

## Reporting Caveats

- Current week (2026-08-08 to 2026-08-14) metrics reflect simulation cutoff at 2026-08-14 17:00:00 before the 18:00:00 operational boundary.
- Store POS tickets for s07 (`pos_s07_tickets`) cover through 2026-08-13; final day transactions synchronize through batch ingestion.
- Guest satisfaction survey views (`view_survey_recipients_and_rate_2026_08_14`) report 0 responses at review cutoff.