# CEO Store Network Performance Ranking Reference

Operational footprint: 20 stores (8 corporate `pos_s01`–`pos_s08`, 12 franchise `fr_f01`–`fr_f12`), 12 franchisees, 3 regions, and 6 districts evaluated between 2026-08-01 and 2026-08-09 14:00:00.

## Terminology

| Term | Definition |
| --- | --- |
| Network Store | Any active store unit in `stores` (20 rows total: 8 corporate, 12 franchised). |
| Guest Throughput | Volume of processed guest orders via `receipts` (corporate) or `franchise_daily_sales_reports`. |
| Ticket Productivity | Net sales productivity per guest transaction across POS and digital channels. |
| Scorecard Rank | Ordinal performance rank (1–20) targeted for population in `sbx_ceo_store_ranking`. |

## Metric Formulas and Thresholds

- **Gross Revenue**: Corporate = SUM(`receipts.total_amount`) ($66,583.33 across 6,854 receipts); Franchise = SUM(`franchise_daily_sales_reports.gross_sales`) ($5,536.00 across 96 daily records).
- **Average Guest Ticket**: Corporate = SUM(`receipts.total_amount`) ÷ COUNT(`receipts.receipt_id`) (network average $9.71); Franchise benchmark = $57.67 per daily report.
- **Hourly Labor Productivity**: SUM(`int_daily_store_sales.net_amount`) ÷ SUM(`int_labor_hours.total_hours`), evaluated against `rpt_labor_productivity_weekly` baseline ($24.00/hr).
- **Void Leakage Ratio**: SUM(`rpt_void_rate_daily.void_amount`) ÷ SUM(`receipts.total_amount`); flags if void total exceeds $19.94/store-day across the 136 `receipt_voids`.

## Status Encodings

| Stored Value | Meaning | Counts Toward Ranking |
| --- | --- | --- |
| `COMPLETED` | Settled register transaction across `pos_tenders` (5,588 rows) | Yes |
| `VOID` | Cancelled line or ticket; tracked in `receipt_voids` (136 rows) | No |
| `REFUND` | Reversal event; deducted via `refunds` (16 rows, $72.00 total) | Deducts gross sales |
| `ZREL` | Loyalty member status tier in `loyalty_members` / daily views | Yes |

## Reporting Caveats

- Corporate store performance uses live register logs (`pos_s01` through `pos_s08`), while franchise stores report via daily summaries (`fr_f01` through `fr_f12`).
- 2026-08-09 contains partial-day data up to 14:00:00; exclude or annualize when computing daily guest throughput.
- Historical archives (`fct_receipts_2026_05`, `2026_06`, `2026_07` at 6,123 rows each) are excluded from the current MTD August evaluation.
- Table `sbx_ceo_store_ranking` contains 0 rows and must be generated directly from `dim_store`, `fct_receipts`, and `franchise_daily_sales_reports`.