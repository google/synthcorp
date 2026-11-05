# Warehouse Mart Release Note: Week 3

## 1. Terminology

| Term | Definition |
| --- | --- |
| `FinanceCopiesSalesMart` | Accounting policy requiring `fin_mart_daily_sales` to retain voided receipts in gross sales calculations. |
| Bean Barn Stores | Acquired store entities integrated into core dimensions and receipt facts via `bb_store_to_store_xref`. |
| `_old` Snapshots | Legacy pre-rebuild table states preserved alongside production models for auditability. |

## 2. Metric Formulas

- **Finance Mart Gross Sales** = SUM(`gross_amount`) across all receipts in `fin_mart_daily_sales` (72 rows, $6,779.38 gross revenue), retaining voided transactions per `FinanceCopiesSalesMart`.
- **Operations Scorecard Sales** = SUM(`net_amount`) in `ops_mart_store_scorecard` (40 rows), strictly filtering out voided receipts where `void_flag = TRUE`.
- **Receipt Fact Total** = SUM(`total_amount`) in `fct_receipts` across 6,378 rows totaling $74,200.41 (operational window 20260808 to 20260816).

## 3. Model Rebuild & Lineage Scope

| Table Name | Active Rows | Scope & Void Handling |
| --- | --- | --- |
| `dim_store` | 27 | Rebuilt dimension; includes Bean Barn store footprints. |
| `dim_product` | 40 | Rebuilt product dimension across retail and menu items. |
| `dim_customer` | 800 | Rebuilt customer dimension covering active registered profiles. |
| `fct_receipts` | 6,378 | Rebuilt fact table; captures all tenders and transaction lines. |
| `rpt_daily_sales_by_store` | 72 | Rebuilt summary fact covering 2026-08-08 through 2026-08-16. |
| `rpt_exec_scorecard_daily` | 9 | Rebuilt executive scorecard covering 2026-08-08 through 2026-08-16. |
| `fin_mart_daily_sales` | 72 | Includes voided receipts per finance revenue policy. |
| `ops_mart_store_scorecard` | 40 | Excludes voided receipts from store operations KPIs. |

## 4. Reporting Caveats

- Queries cross-joining `fin_mart_daily_sales` and `ops_mart_store_scorecard` will produce variance on ticket counts and revenue due to divergent void exclusion logic.
- Snapshot archive tables (`dim_store_old`, `dim_product_old`, `dim_customer_old`, `fct_receipts_old`, `rpt_daily_sales_by_store_old`, `rpt_exec_scorecard_daily_old`) currently hold 0 rows following partition cutover.
- Data across rebuilt marts covers the operational window of 2026-08-08 through 2026-08-16; earlier periods reside in historical monthly archives.