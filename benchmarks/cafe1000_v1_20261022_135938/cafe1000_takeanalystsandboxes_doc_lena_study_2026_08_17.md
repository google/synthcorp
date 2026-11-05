# Lena Franchise Royalty Reconciliation and Bean Barn Tax Normalisation

Operational verification reference for contract royalty bases across 12 franchisees and tax inclusion normalisation for 6 Bean Barn stores as of 2026-08-17 14:00:00.

## Terminology

| Term | Definition |
| --- | --- |
| Royalty Base | Net daily revenue across `franchise_daily_sales_reports` used to compute contractual fee schedule obligations. |
| Tax Normalisation | Extraction of inclusive point-of-sale tax from Bean Barn tickets (`bb_tbl_ticket`, `bb_tbl_ticket_line`) to isolate unburdened net merchandise sales. |
| Store Cross-Reference | Identifier bridge mapping 6 legacy Bean Barn locations (`bb_tbl_store`) to unified network store codes in `bb_store_to_store_xref`. |

## Bespoke Metric Formulas & Thresholds

- **Franchise Daily Sales Base**: SUM(`gross_amount`) from `franchise_daily_sales_reports`; totals $11,176.00 across 192 records with a store-day benchmark mean of $58.21.
- **Contract Royalty Accrual**: SUM(`royalty_amount`) from `franchise_royalty_summary`; totals $125,040.00 across 24 records, averaging $5,210.00 per settlement schedule.
- **Bean Barn Net Sales**: SUM(`line_total`) from `bb_tbl_ticket_line`; yields $110,242.75 across 20,731 lines ($5.32 average ticket line) before local single-tier tax distribution (`bb_tbl_tax_rate`, 1 rate row).
- **Staged Bean Barn Ticket Net**: SUM(`total_amount`) from `stg_bb_tickets`; totals $3,433.87 across 313 transactions with a $10.97 average ticket amount.

## Status and Tax Encodings

| Stored Value | Meaning | Counts Toward Royalty / Sales |
| --- | --- | --- |
| `ACTIVE` | Executed franchise contract in `franchise_agreements` (12 rows, all dated 2026-01-15). | Yes |
| `INCLUSIVE` | Single tax category in `bb_tbl_tax_group` requiring subtraction from gross ticket amount. | Deducted |
| `ZREL` | Zero-revenue loyalty redemption or release flag verified in daily audit views. | No |
| `SETTLED` | Closed register and drawer reconciliations in `bb_tbl_drawer_count` (108 records, $65,400.00). | Yes |

## Reporting Caveats

- `sbx_lena_bb_tax_normalised`, `sbx_lena_bb_tax_normalised_v2`, and `sbx_lena_franchise_royalty_check` contain 0 rows; queries must read directly from raw tables (`franchise_daily_sales_reports`, `bb_tbl_ticket`).
- `franchise_daily_sales_reports` bounds reporting to 2026-08-01 through 2026-08-16 (192 records); records past 2026-08-16 are unposted.
- Staged exports (`bb_bb01_*` through `bb_bb06_*`) only contain operational tickets for 2026-08-15 and 2026-08-16 (313 rows total in `stg_bb_tickets`).
- `franchise_fee_schedules` contains 0 rows; agreements rely strictly on the 12 active records in `franchise_agreements`.