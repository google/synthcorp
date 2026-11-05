# Franchisee f05 Weekly Pack Summary — Week Ending 2026-08-14

Operational reference for franchisee `f05` weekly pack reporting, net sales aggregation, royalty settlement, and inventory audit.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Franchisee audit bundle stored in `fr_f05_weekly_pack` (2 rows generated). |
| Daily Sales Report | POS batch summary in `fr_f05_daily_sales` (13 rows, $698.00 total gross). |
| Daily Inventory | Item stock ledger recorded in `fr_f05_daily_inventory` (78 rows). |
| Daily Labor | Shift operational records captured in `fr_f05_daily_labor` (13 rows). |

## 2. Metric Formulas

- **Net Sales** = SUM(`gross_sales` - `discounts`) from `fr_f05_daily_sales`; totals $698.00 across 13 recorded dates (average $53.69 per report).
- **Royalty Base** = Net sales reportable under `franchise_agreements` (effective 2026-01-15), feeding central `franchise_royalty_summary`.
- **Receipt Count** = SUM(`receipt_count`) logged in `fr_f05_daily_sales` over the operational window 2026-08-01 through 2026-08-13.
- **Inventory On Hand** = Ending unit balance in `fr_f05_daily_inventory`, evaluated across 78 inventory movement checkpoints.

## 3. Entity & Agreement Encodings

| Stored Value | Meaning | Counts Toward Pack |
| --- | --- | --- |
| `f05` | Designated franchisee identifier in `franchisees` and `dim_franchisee`. | Yes |
| `fr_f05_daily_sales` | Store-level sales feed (13 daily records, $698.00 gross). | Yes |
| `fr_f05_daily_labor` | Store-level labor logs (13 daily records). | Yes |
| `fr_f05_daily_inventory` | Periodic ingredient/goods balances (78 item records). | Yes |
| `franchise_weekly_packs` | Enterprise-level pack rollup (0 rows; unmerged). | No |

## 4. Reporting Caveats

- Operating window in `fr_f05_daily_sales` spans 2026-08-01 to 2026-08-13; sales for 2026-08-14 are unposted as of 17:00:00.
- Enterprise table `franchise_weekly_packs` holds 0 rows; summary reporting must read directly from `fr_f05_weekly_pack` (2 rows).
- Franchisee `f05` average daily sales ticket is $53.69, trailing the 12-franchisee system average of $58.13 across `franchise_daily_sales_reports` (156 rows, $9,068.00 gross).
- Agreement terms index to `franchise_agreements` baseline dated 2026-01-15 across all 12 territories.