# Analytics Warehouse & Reporting Mart Specification

## Terminology

| Term | Definition |
| --- | --- |
| Reporting Mart (`rpt_*`) | 40 downstream consumption tables deployed on Day 8 covering sales, labor, COGS, supply chain, delivery, and executive KPIs. |
| POS Export Batch | Raw staging batch; 56 batches recorded between 2026-08-01 and 2026-08-07 across 18 registers. |
| Delivery Dispute | Platform chargebacks logged across DoorDash (`dd_adjustments`: 24 rows, -$34.60) and UberEats (`ue_disputes`: 24 rows, -$37.40). |
| Royalty Summary | Monthly franchise billing base; 12 franchisee records in `franchise_royalty_summary` totaling $61,440.00 ($5,120.00 average). |

## Bespoke Metric Formulas

- **Gross POS Sales** = SUM(`receipts.total_amount`), reading 6,123 receipts totaling $58,062.50 across 20 stores.
- **Third-Party Delivery Payouts** = SUM(`dd_payouts.amount`) + SUM(`ue_settlements.amount`), totaling $15,000.00 (8 DoorDash payouts) and $11,500.00 (8 UberEats settlements).
- **Wholesale Fulfillment Match** = SUM(`wholesale_invoices.total_amount`) ÷ SUM(`wholesale_orders.total_amount`), reading 74 orders ($22,200.00) against 74 invoices ($22,200.00).
- **Counter Refund Rate** = SUM(`refunds.amount`) ÷ SUM(`receipts.total_amount`), reading 16 refunds ($72.00) against $58,062.50 in gross receipts.

## Status Code Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `dim_status_code` | 8 primary warehouse status code reference rows | Yes |
| `receipt_voids` | 122 counter item voids excluded from net sales | No |
| `pos_sync_errors` | 2 failed register ingestion records requiring retry | No |
| `wholesale_price_tiers` | 3 active wholesale commercial pricing tiers | Yes |

## Reporting Caveats

- All 40 `rpt_*` data mart tables contain 0 rows at simulation timestamp 2026-08-08 11:00:00 prior to ETL pipeline materialization.
- Operating store timezone is fixed to `America/Los_Angeles` across all 20 operating stores (`dim_store` has 21 records).
- `franchise_daily_sales_reports` covers 2026-08-01 to 2026-08-07 (84 rows, $4,828.00 total) across 12 franchisees; Day 8 reports are not yet ingested.
- Weekly delivery reconciliation mart inputs (`ext_dd_reconciliation_20260805` and `ext_ue_reconciliation_20260805`) contain exactly 20 rows each for week 1.