# Warehouse Model Guide: Pre-Aggregated Rollups (`agg_`)

## Terminology

| Term | Definition |
| --- | --- |
| `agg_sales_store_day` | Daily store rollup of gross revenue, discounts, net sales, tax, tips, and ticket counts. |
| `agg_sales_store_hour` | Hourly store profile tracking intraday revenue surges and guest footfall. |
| `agg_labor_store_day` | Daily store rollup of scheduled vs actual hours, overtime, and labor cost ratios. |
| `agg_inventory_store_day` | Daily store closing on-hand stock balances, waste logs, and runout projections. |

## Bespoke Metric Formulas

- **Gross Revenue** = `SUM(receipt_lines.line_total)` totaling $59,832.85 across 13,758 line items.
- **Net Sales** = `SUM(receipts.total_amount) - SUM(refunds.amount)`, reading 6,123 `receipts` ($58,062.50) and 16 `refunds` ($72.00).
- **Average Order Value (AOV)** = `SUM(receipts.total_amount) / COUNT(receipts.receipt_id)`, baseline $9.48.
- **Labor-to-Sales Ratio** = `SUM(fct_time_punches.gross_pay) / SUM(agg_sales_store_day.net_sales)`, evaluated across 477 time punches.

## Status Encodings

| Stored Value | Meaning | Counts in Aggregates |
| --- | --- | --- |
| `COMPLETED` | Fully settled receipt across 5,884 `receipt_payments`. | Yes |
| `VOIDED` | Pre-tender cancellation recorded in 122 `receipt_voids`. | No |
| `REFUNDED` | Post-tender refund recorded across 16 `refunds`. | No |
| `ZREL` | Unreleased member state identified in `view_member_zrel_count_2026_08_08`. | No |

## Reporting Caveats

- Rollup tables `agg_sales_store_day`, `agg_sales_store_hour`, `agg_labor_store_day`, and `agg_inventory_store_day` hold 0 rows as of 2026-08-08 13:00:00; analytics must scan base fact tables.
- In-store register close-outs cover 2026-08-01 through 2026-08-07 across 121 `pos_z_reports` and 126 `register_reconciliations`; Day 8 (2026-08-08) is unclosed.
- Franchise daily summaries are limited to 84 records in `franchise_daily_sales_reports` ($4,828.00 gross, 12 franchisees) spanning 2026-08-01 through 2026-08-07.
- External delivery aggregations partition into 451 `dd_orders` ($3,883.00) and 418 `ue_orders` ($3,518.00); do not combine directly with counter POS tickets without channel tagging.