# Franchisee f10 Weekly Pack Summary — Week Ending 2026-08-21

## 1. Terminology

| Term | Definition |
| --- | --- |
| Franchisee Daily Report | Record in `fr_f10_daily_sales` tracking daily store sales and register totals. |
| Weekly Pack | Assembled compliance pack stored in `fr_f10_weekly_pack` (3 rows across history). |
| Daily Inventory Position | Snapshot row in `fr_f10_daily_inventory` tracking item on-hand counts. |
| Card Settlement | Card batch settlement record captured in `card_settlements`. |

## 2. Bespoke Metric Formulas

- **Net Sales (f10)** = SUM(`gross_amount`) - SUM(`discount_amount`) from `fr_f10_daily_sales` (accumulated $1,144.00 across 20 reported days, average ticket $57.20).
- **Royalty Base** = SUM(`net_sales`) subject to franchise agreement terms from `franchise_royalty_summary` (network volume: 36 records totaling $188,220.00, average $5,228.33).
- **Daily Receipt Count** = COUNT(`receipt_id`) aggregated from `receipts` (chain volume: 16,112 rows, total value $178,032.88, average ticket $11.05).
- **Inventory On Hand** = SUM(`on_hand_qty`) from `fr_f10_daily_inventory` (120 records logged for `f10` across the operational window).
- **Settlement Net Total** = SUM(`settlement_amount`) - SUM(`processing_fee`) in `card_settlements` (network volume: 168 settlement batches totaling $3,984.28, average batch $23.72).

## 3. Status Code Encodings

| Stored value | Meaning | Counts toward royalty |
| --- | --- | --- |
| `ACTIVE_L2` | Active franchise operating tier under agreement | Yes |
| `ZREL` | Zero-price promotional release line on ticket | No |
| `VOID` | Cancelled or voided ticket recorded in `pos_voids_raw` | No |
| `COMP` | Complimentary item logged in discount audit tables | No |

## 4. Reporting Caveats

- Simulation cutoff is 2026-08-21 17:00:00; daily records in `fr_f10_daily_sales`, `fr_f10_daily_labor`, and `fr_f10_daily_inventory` run through 2026-08-20 (20 daily records each).
- Final settlements for 2026-08-21 evening close are excluded from card reconciliation until the register batch closes at 18:00:00.
- `view_weekly_franchise_compliance_2026_08_21` contains 240 compliance rows across all 12 franchise territories and must be filtered to `franchisee_id = 'f10'`.
- Production table `franchise_weekly_packs` is unpopulated (0 rows); pack queries must read directly from the franchisee table `fr_f10_weekly_pack`.