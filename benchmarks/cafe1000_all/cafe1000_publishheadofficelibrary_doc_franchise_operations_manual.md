# Franchise Operations Manual: Daily Sales Reporting Policy

## 1. Terminology

| Term | Definition |
| --- | --- |
| Daily Sales Report | Aggregated end-of-day summary per store transmitted by franchisees into `franchise_daily_sales_reports` or `fr_<code>_daily_sales`. |
| Summary Feed | Batch daily store telemetry ingest; explicitly excludes granular transactions, `receipts`, and `receipt_lines`. |
| Franchise Territory | Designated operating zone assigned under 1 of the 12 `franchise_territories`. |

## 2. Metrics

- **Reported Daily Gross** = SUM(`gross_sales`) from `franchise_daily_sales_reports` or `fr_<code>_daily_sales` per store-day record.
- **Reported Daily Net** = `gross_sales` − `discounts` − `refunds` reading columns from `franchise_daily_sales_reports`.
- **Summary Transmission Compliance** = COUNT(DISTINCT `report_date`) ÷ expected operating days per franchisee store; target threshold is 1.0.

## 3. Status encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `SUBMITTED` | Daily summary payload ingested into `franchise_daily_sales_reports`. | Yes |
| `PENDING` | Summary transmission awaiting ingestion or end-of-day store close. | No |
| `MISSING` | No store summary transmission recorded for the operating date. | No |

## 4. Reporting caveats

- Head office never receives itemized transaction lines (`receipts`, `receipt_lines`) from franchise stores; basket analysis cannot be executed for franchise units.
- All 12 `franchise_agreements` share execution date 2026-01-15 across 12 `franchisees` and 12 `franchise_territories`.
- As of 2026-08-01 05:00:00, `franchise_daily_sales_reports` contains 0 rows in the simulation database.
- Total network spans 20 `stores`; store-level reporting must query franchisee summaries via `franchise_daily_sales_reports` or `fr_<code>_daily_sales` rather than POS receipt streams.