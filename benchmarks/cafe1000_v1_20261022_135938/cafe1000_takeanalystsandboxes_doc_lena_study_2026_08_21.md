# Lena Franchise Royalty and Bean Barn Tax Normalisation Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Franchise Royalty Base | Net reportable sales from `franchise_daily_sales_reports` subject to contractual fee terms in `franchise_agreements`. |
| BB Tax Normalisation | Backing out embedded sales tax from `bb_tbl_ticket_line` prices via `bb_tbl_tax_rate` to match net POS reporting. |
| Daily Sales Pack | 20-day batch filing in `franchise_daily_sales_reports` submitted across 12 franchisees (`fr_f01` through `fr_f12`). |

## 2. Bespoke Metric Formulas

- **Reported Franchise Daily Sales** = SUM(`gross_amount`) from `franchise_daily_sales_reports`; baseline is $13,976.00 across 240 records (avg $58.23).
- **Assessed Royalty Obligation** = SUM(`gross_amount`) evaluated in `franchise_royalty_summary`; sums to $125,040.00 across 24 rows ($5,210.00 avg).
- **Bean Barn Net Sales Normalisation** = `line_total` ÷ (1 + `tax_rate`), reading `bb_tbl_ticket_line` ($115,225.50 across 21,780 lines) against `bb_tbl_tax_rate` (1 row).
- **Ticket Tender Coverage** = SUM(`tender_amount`) from `bb_tbl_ticket_tender` ($112,471.00, 12,779 rows) ÷ SUM(`ticket_total`) from `bb_tbl_ticket` ($118,649.50, 13,521 rows).

## 3. Status and Entity Encodings

| Stored entity / code | Meaning | Counts toward revenue |
| --- | --- | --- |
| `franchise_agreements` | 12 executed contracts effective 2026-01-15. | Yes |
| `bb_tbl_store` | 6 legacy Bean Barn retail store units. | Yes |
| `sbx_lena_bb_tax_normalised` | Sandbox tax normalisation output (0 rows stored). | No |
| `sbx_lena_franchise_royalty_check` | Sandbox royalty audit output (0 rows stored). | No |

## 4. Reporting Caveats

- `sbx_lena_bb_tax_normalised`, `sbx_lena_bb_tax_normalised_v2`, and `sbx_lena_franchise_royalty_check` hold 0 rows as of 2026-08-21 14:00:00; pipelines must pull directly from core staging and operational tables.
- All 12 franchise sales feeds (`fr_f01_daily_sales` to `fr_f12_daily_sales`) contain exactly 20 daily records covering 2026-08-01 through 2026-08-20.
- Bean Barn store mapping (`bb_store_to_store_xref`) encompasses 6 stores, while the enterprise footprint in `stores` tracks 26 total stores across 2 brands.
- `franchise_fee_schedules`, `royalty_statements`, and `royalty_statement_lines` contain 0 rows; calculations must derive from `franchise_daily_sales_reports` and `franchise_royalty_summary`.