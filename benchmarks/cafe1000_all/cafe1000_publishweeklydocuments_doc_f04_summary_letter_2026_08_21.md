# Franchisee f04 Weekly Pack Summary Reference

Reference rules for franchisee `f04` weekly packs through week ending 2026-08-21 18:00:00 (simulation state 2026-08-21 17:00:00).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Aggregated reporting statement stored in `fr_f04_weekly_pack` (3 rows across history). |
| Daily Sales Report | Source ledger from `fr_f04_daily_sales` (20 rows, $1,192.00 gross revenue, $59.60 avg ticket). |
| Royalty Base | Net sales total qualifying for corporate fee assessment across 12 franchise territories. |
| Inventory Position | Store-level on-hand tracking in `fr_f04_daily_inventory` (120 rows through 2026-08-20). |

## 2. Bespoke Metric Formulas

- **Weekly Net Sales** = SUM(`gross_amount` - `discount_amount`) from `fr_f04_daily_sales` across the 7-day reporting cycle ending 2026-08-21; feeds `view_weekly_sales_summary_2026_08_21`.
- **Royalty Base** = SUM(`net_sales`) from `franchise_daily_sales_reports` minus non-royalty items; corporate pool reflects 36 statement rows in `franchise_royalty_summary` totaling $188,220.00.
- **Weekly Receipt Count** = COUNT(`receipt_id`) from `receipts` filtered by store; requires validation against `fr_f04_daily_sales` row volume (20 operational report records).
- **Inventory On Hand** = SUM(`quantity_on_hand`) from `fr_f04_daily_inventory` evaluating 120 recorded item balances; variance reconciles against `view_weekly_inventory_variance_2026_08_21` (24 rows system-wide).
- **Settlement Amount** = SUM(`net_sales` * `royalty_rate`) + `marketing_fee` read from `dim_franchisee` and `franchise_agreements` (12 active agreements dated 2026-01-15).

## 3. Status Encodings

| Stored value | Meaning | Royalty Base |
| --- | --- | --- |
| `ZREL` | Standard released sale eligible for royalty calculation | Yes |
| `ACTIVE_L2` | Active franchise compliance status recorded in audit pack | Yes |
| `VOID` | Voided transaction logged in `receipt_voids` (316 rows corporate) | No |
| `REFUND` | Reversal logged in `refunds` (40 rows, $264.00 total) | No |

## 4. Reporting Caveats

- `franchise_daily_sales_reports` covers 240 rows with the latest record on 2026-08-20; sales for 2026-08-21 remain unclosed prior to 18:00:00 cut-off.
- Franchisee `f04` daily sales count matches exactly 20 days between 2026-08-01 and 2026-08-20.
- `fr_f04_daily_labor` contains 20 rows and must not be merged directly into POS tender settlements.
- The global table `franchise_weekly_packs` holds 0 rows; all pack summaries must query `fr_f04_weekly_pack` directly.