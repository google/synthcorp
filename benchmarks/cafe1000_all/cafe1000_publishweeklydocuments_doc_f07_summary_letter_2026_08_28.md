# Franchisee f07 Weekly Pack Summary — Week Ending 2026-08-28

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Franchisee summary bundle stored in `fr_f07_weekly_pack` (4 rows). |
| Daily Sales Report | POS batch report in `fr_f07_daily_sales` (27 rows, 2026-08-01 to 2026-08-27). |
| Daily Inventory | Daily closing stock positions logged in `fr_f07_daily_inventory` (162 rows). |
| Daily Labor | Shift and punch summary recorded in `fr_f07_daily_labor` (27 rows). |

## 2. Bespoke Metric Formulas

- **Weekly Net Sales** = SUM(`gross_amount`) - SUM(`refunds_amount`) from `fr_f07_daily_sales`; f07 recorded 27 daily reports totaling $1,494.00 gross revenue with a $55.33 average ticket.
- **Royalty Base** = SUM(`royalty_base`) across franchise agreements; 12 franchise agreements executed 2026-01-15, with `franchise_royalty_summary` posting $248,880.00 across 48 entries.
- **Receipt Counts** = COUNT(`receipt_id`) in `receipts`; enterprise volume is 22,399 records ($263,248.00 gross, $11.75 average ticket; f07 daily reports cover 27 operating dates).
- **Inventory on Hand** = COUNT(`inventory_id`) in `fr_f07_daily_inventory` (162 store position records across 27 dates, ending 2026-08-27).
- **Settlement Summary** = SUM(`settlement_amount`) matching `card_settlements` (224 rows totaling $5,631.20) against daily batch exports.

## 3. Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Zero-released loyalty member status from `view_member_zrel_count_2026_08_28`. | Yes |

## 4. Reporting Caveats

- `fr_f07_daily_sales`, `fr_f07_daily_labor`, and `fr_f07_daily_inventory` cover 2026-08-01 to 2026-08-27; the 2026-08-28 close is excluded as the simulation timestamp is 2026-08-28 17:00:00.
- `royalty_statements` contains 12 records with $0.00 gross amount; July statement reconciliations (`ext_royalty_statements_july`, `tmp_royalty_recalc_july`) also show $0.00.
- Central table `franchise_weekly_packs` contains 0 rows; weekly reporting relies entirely on isolated partition table `fr_f07_weekly_pack` (4 rows).
- Compliance monitoring view `view_weekly_franchise_compliance_2026_08_28` tracks 324 records across all 12 franchisees.