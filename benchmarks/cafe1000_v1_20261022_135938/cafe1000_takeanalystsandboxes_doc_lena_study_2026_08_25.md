# Lena Franchise Royalty Reconciliation and Bean Barn Tax Normalisation

## Terminology

| Term | Definition |
| --- | --- |
| Royalty Base | Net sales recorded across `franchise_daily_sales_reports` (288 rows) excluding sales tax. |
| Bean Barn Ticket | Point-of-sale record from `bb_tbl_ticket` (14,156 rows) or staging table `stg_bb_tickets` (1,556 rows). |
| Tax Normalisation | Extraction of tax-inclusive sales from `bb_tbl_ticket_line` using `bb_tbl_tax_rate` (1 row). |
| Franchise Pack | Daily and weekly sales submission spanning 12 franchise operators (`fr_f01` through `fr_f12`). |

## Metric Formulas and Thresholds

- **Franchise Daily Gross Revenue** = SUM(`gross_amount`) across `franchise_daily_sales_reports`; totals $16,708.00 across 288 rows (average $58.01 per report).
- **Royalty Assessment Base** = SUM(`royalty_base`) from `franchise_royalty_summary`; evaluates to $188,220.00 across 36 rows (average $5,228.33).
- **Bean Barn Extracted Net Line Sales** = SUM(`line_subtotal`) in `bb_tbl_ticket_line` ($120,222.50 across 22,832 lines) reconciled against `bb_tbl_ticket_tender` ($120,039.50 across 13,414 lines).
- **Staged Tax Variance** = `stg_bb_tenders` gross ($18,450.00) minus `stg_bb_ticket_lines` gross ($12,454.50) across 1,556 records in `stg_bb_tickets`.

## Status Code Encodings

| Stored value | Meaning | Counts toward royalty |
| --- | --- | --- |
| `ACTIVE` | Agreement executed on 2026-01-15 in `franchise_agreements` (12 rows). | Yes |
| `ZREL` | Zero-revenue loyalty event flagged in daily audit logs. | No |
| `MIGRATED` | Archived ticket state in `bb_tbl_ticket_migrated_bak_20260822` (13,551 rows). | No |

## Reporting Caveats

- Sandbox tables `sbx_lena_bb_tax_normalised`, `sbx_lena_franchise_royalty_check`, and `sbx_lena_bb_tax_normalised_v2` contain 0 rows; queries must read raw source tables directly.
- The pipeline intermediate table `int_franchise_royalty_base` contains 0 rows; calculations must derive from `franchise_daily_sales_reports` or `franchise_royalty_summary`.
- The reporting window for `franchise_daily_sales_reports` spans 2026-08-01 through 2026-08-24, containing exactly 24 daily rows per franchise store (`fr_f01_daily_sales` to `fr_f12_daily_sales`).
- Bean Barn store ticket exports (`bb_bb01_ticket_export` through `bb_bb06_ticket_export`) are restricted to the 10-day period 2026-08-15 to 2026-08-24.