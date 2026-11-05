# Marco Board Deck Sales Reconciliation — Days 1–24 Reference

Operational validation reference for model `sbx_marco_board_deck_sales_final2` evaluating Days 1–24 performance across corporate and franchise networks, with Bean Barn excluded.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Chain Store Net | POS sales across company stores S01–S08 excluding Bean Barn brand units. |
| Franchise Base | Gross sales reported across 12 operators (`fr_f01`–`fr_f12`) via daily sales packs. |
| Excluded Brand | Bean Barn entities mapped to staging tables `stg_bb_*` (retained at 0 active rows). |
| Board Pack Revenue | Validated flash monthly top-line recorded in `rpt_board_pack_monthly` ($9,104.81). |

## 2. Bespoke Metric Formulas

- **Reconciled Core Gross Revenue** = SUM(`gross_amount`) across `receipts` ($66,583.33, 6,854 rows) minus Bean Barn receipts where `brand_id = 'Bean Barn'`.
- **Franchise Gross Contribution** = SUM(`sales_amount`) in `franchise_daily_sales_reports` ($5,536.00 across 96 records; average ticket $57.67).
- **Comp Ratio Threshold** = SUM(`comp_amount`) ÷ SUM(`gross_sales`) evaluated against `rpt_shift_comp_ratio_daily` ($202.53 across 8 store records; threshold is 0.05).
- **POS Tender Settlement Match** = SUM(`tender_amount`) from `pos_tenders` ($58,477.37, 5,588 rows) minus SUM(`total_amount`) from `pos_z_reports` ($58,477.37, 137 records) = 0.00.

## 3. Status and Brand Encodings

| Stored value | Meaning | Counts toward reconciliation |
| --- | --- | --- |
| `Marco Core` | Primary brand across 20 corporate and franchise stores | Yes |
| `Bean Barn` | Acquired brand isolated in `stg_bb_*` schemas (0 rows) | No |
| `COMPLETED` | Fully settled POS receipt in `receipt_payments` (6,589 rows) | Yes |
| `VOID` | Cancelled line item recorded in `receipt_voids` (136 rows) | No |

## 4. Reporting Caveats

- Model `sbx_marco_board_deck_sales_final2` is unmaterialized (0 rows) and must derive directly from `pos_s01_tickets` through `pos_s08_tickets`.
- Stores S01 and S02 log 24 Z-reports each (`pos_s01_z_reports`, `pos_s02_z_reports`), whereas stores S03 through S08 log 16 reports each.
- All 10 staging tables prefixed with `stg_bb_*` contain 0 records; queries must strictly filter `brand_id` to prevent null joins.
- Historical archives (`receipts_archive_2026_05`, `_06`, `_07`) hold identical totals (6,123 rows, $58,062.50 each) and must not be combined with August flash data.