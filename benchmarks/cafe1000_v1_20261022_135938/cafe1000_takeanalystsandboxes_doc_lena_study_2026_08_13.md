# Lena Franchise Royalty Reconciliation and Bean Barn Tax Normalisation

Operational coverage spans 12 franchisees, 144 daily sales reports ($8,340.00 gross revenue), and 12 royalty summaries ($61,440.00) between 2026-08-01 and 2026-08-12.

## 1. Business Terminology

| Term | Definition |
| --- | --- |
| Royalty Base | Net reportable sales per franchise agreement clause, excluding sales tax and verified refunds. |
| Tax Normalisation | Backing out embedded sales tax from gross register totals to standardize Bean Barn with corporate reporting. |
| Daily Sales Pack | Daily store-level reporting unit recorded across franchisee feeds `fr_f01_daily_sales` through `fr_f12_daily_sales`. |
| Settlement Summary | Period-level franchise settlement record stored in `franchise_royalty_summary`. |

## 2. Metric Formulas and Thresholds

- **Franchise Daily Royalty Base** = SUM(`gross_sales`) − SUM(`tax_amount`) − SUM(`refunds`) using columns from `franchise_daily_sales_reports`.
- **Bean Barn Normalised Net Sales** = `gross_amount` / (1 + `tax_rate`) using `tax_rates` joined by jurisdiction.
- **Contract Royalty Fee** = `royalty_base` × `royalty_rate` sourced from `franchise_agreements` (effective date 2026-01-15).
- **Audit Discrepancy Threshold** = Variance flag raised when ABS(`franchise_daily_sales_reports.gross_sales` − SUM(`fr_fxx_daily_sales.amount`)) > $0.00.

## 3. Status Code Encodings

| Stored value | Meaning | Included in Royalty Base |
| --- | --- | --- |
| `ACTIVE` | Valid agreement or operational store record. | Yes |
| `ZREL` | Zero-revenue promotional or reward redemption line. | No |
| `TAX_INCL` | Bean Barn gross transaction containing embedded sales tax. | Yes (Post-normalisation) |
| `PENDING` | Unreconciled daily report line awaiting audit confirmation. | No |

## 4. Reporting Caveats

- Analytical sandbox models `sbx_lena_bb_tax_normalised`, `sbx_lena_bb_tax_normalised_v2`, and `sbx_lena_franchise_royalty_check` contain 0 rows; production reconciliation must build directly from `franchise_daily_sales_reports` and `fr_f01_daily_sales`–`fr_f12_daily_sales`.
- Table `int_franchise_royalty_base` contains 0 rows; queries cannot rely on intermediate layers and must compute bases directly from stage models.
- Operational window for franchise daily reporting is strictly 2026-08-01 to 2026-08-12 (12 records per franchisee across 12 franchisees).
- All 12 `franchise_agreements` share a single contract date of 2026-01-15; tax jurisdiction lookups must match against the 4 active records in `tax_rates`.