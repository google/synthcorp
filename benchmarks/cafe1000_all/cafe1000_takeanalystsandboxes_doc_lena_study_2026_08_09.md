# Lena Franchise Royalty & Bean Barn Tax Reference

Simulation state as of 2026-08-09 14:00:00 across 20 stores (12 franchisees, 2 brands, 3 regions, 4 tax jurisdictions).

## Terminology

| Term | Definition |
| --- | --- |
| Royalty Base | Net sales derived from daily reports excluding sales tax and authorized comps. |
| Inclusive Tax Strip | Deductive formula converting gross receipts to net sales for tax-inclusive pricing. |
| DSR | Franchise Daily Sales Report (`franchise_daily_sales_reports`), 96 rows logged (2026-08-01 to 2026-08-08). |
| Royalty Summary | Period franchisee roll-up (`franchise_royalty_summary`), 12 records totaling $61,440.00. |

## Bespoke Formulas & Thresholds

- **Tax-Normalised Net Sales (Bean Barn)** = `gross_amount` ÷ (1 + `tax_rates.rate_percent`), stripping tax embedded in POS items across 4 tax rates effective 2026-08-01 02:00:00.
- **Contract Royalty Base** = SUM(`franchise_daily_sales_reports.gross_sales`) - SUM(`franchise_daily_sales_reports.tax_amount`) - SUM(`franchise_daily_sales_reports.discounts`). DSR gross totals $5,536.00 across 96 rows (average ticket $57.67).
- **Contract Fee Calculation** = Contract Royalty Base × `franchise_agreements.royalty_rate`. Applies to 12 active agreements signed 2026-01-15.
- **Franchise Audit Threshold** = Flag variance if `franchise_royalty_summary.royalty_amount` diverges from calculated fee by > $0.00. Current mean royalty ticket is $5,120.00 across 12 summaries.

## Status Encodings

| Stored value | Meaning | Royalty Base Count |
| --- | --- | --- |
| `franchise_agreements` (12 rows) | Active contract baseline executing from 2026-01-15 | Yes |
| `tax_jurisdictions` (4 rows) | Statutory rate domains mapped to stores | Excluded |
| `pos_voids_raw` (117 rows) | Counter transactions voided prior to tender | Excluded |
| `refunds` (16 rows) | Post-tender reversals ($72.00 total, average $4.50) | Excluded |

## Reporting Caveats

- `sbx_lena_bb_tax_normalised` and `sbx_lena_franchise_royalty_check` currently contain 0 rows; calculations must execute against `franchise_daily_sales_reports` and `tax_rates` directly.
- The 96 DSR rows span 12 store partitions (`fr_f01_daily_sales` through `fr_f12_daily_sales`, 8 rows each, 2026-08-01 to 2026-08-08) and must be unioned for global audits.
- POS terminal exports contain 3 unassigned records in `pos_sync_errors`; disregard from tax adjustments.
- Wholesale order lines (129 rows, $7,740.00) are brand roastery operations, not store retail sales; exclude from franchisee DSR bases.