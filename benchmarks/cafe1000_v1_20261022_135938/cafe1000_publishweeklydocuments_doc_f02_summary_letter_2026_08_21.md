# Franchisee f02 Weekly Pack Summary Reference — Week Ending 2026-08-21

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Consolidated franchisee statement bundle stored in `fr_f02_weekly_pack` (3 rows). |
| Daily Sales Report | Per-day store sales feed in `fr_f02_daily_sales` (20 rows, $1,132.00 total, $56.60 average). |
| Royalty Base | Qualifying net sales subject to fee schedule per franchise agreement dated 2026-01-15. |
| Inventory On Hand | Daily balance positions logged in `fr_f02_daily_inventory` (120 rows). |

## 2. Metric Formulas & Thresholds

- **Weekly Net Sales** = SUM(`net_amount`) from `fr_f02_daily_sales`; total accumulated across the 20-day window (2026-08-01 to 2026-08-20) is $1,132.00.
- **Royalty Base** = SUM(`gross_sales`) − SUM(`refund_total`) from `fr_f02_daily_sales`; contributes to network `franchise_royalty_summary` (36 rows, $188,220.00 gross).
- **Receipt Counts** = COUNT(`receipt_id`) from POS receipts; excludes cancelled transactions logged in `receipt_voids` (316 rows network-wide).
- **Inventory Variance** = SUM(`physical_qty` − `system_qty`) evaluated in `view_weekly_inventory_variance_2026_08_21` (24 rows).

## 3. Status Encodings

| Stored value | Meaning | Counts toward royalty / settlement |
| --- | --- | --- |
| `COMPLETED` | Fully tendered sales transaction. | Yes |
| `VOID` | Cancelled before tender; logged in `receipt_voids`. | No |
| `REFUNDED` | Reversed transaction; deducted via `refunds` (40 rows, $264.00). | Deducts from base |
| `ZREL` | Zero-revenue loyalty/reward redemption in `member_zrel_count_2026_08_21`. | No |

## 4. Reporting Caveats

- Table `franchise_weekly_packs` has 0 rows; weekly packs must be queried from `fr_f02_weekly_pack` (3 rows).
- Operating data in `fr_f02_daily_sales` spans 2026-08-01 through 2026-08-20; 2026-08-21 has not yet posted daily batch totals at 17:00:00.
- Payment reconciliations in `card_settlements` total 168 rows ($3,984.28 gross) across the brand and settle separately from POS drawer counts.
- Compliance auditing for the week ending 2026-08-21 18:00:00 relies on `view_weekly_franchise_compliance_2026_08_21` (240 rows across 12 franchisees).