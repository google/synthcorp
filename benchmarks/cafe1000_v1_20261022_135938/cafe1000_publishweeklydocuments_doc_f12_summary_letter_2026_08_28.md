# Franchisee f12 Weekly Pack Summary Reference

Operational reference for franchisee `f12` weekly pack summary letter for the week ending 2026-08-28 18:00:00 (simulation timestamp 2026-08-28 17:00:00).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Franchisee f12 | One of 12 operating franchise agreements executed 2026-01-15. |
| Weekly Pack | Weekly compliance pack aggregate stored in `fr_f12_weekly_pack` (4 rows total). |
| Daily Sales Report | Source sales audit row in `fr_f12_daily_sales` (27 rows, 2026-08-01 to 2026-08-27). |
| Daily Inventory | Periodic snapshot in `fr_f12_daily_inventory` (162 rows total). |
| Settlement Summary | Net calculation reconciling card processing, DoorDash, and UberEats distributions against royalty charges. |

## 2. Metric Formulas & Thresholds

- **Weekly Net Sales**: SUM(`gross_sales`) − SUM(`discounts`) − SUM(`refunds`) from `fr_f12_daily_sales`. Franchisee f12 accumulated $1,570.00 across 27 reporting days (average $58.15/day).
- **Royalty Base**: Equal to weekly Net Sales from `franchise_daily_sales_reports` (network total $18,732.00 across 324 records; network `franchise_royalty_summary` has 48 rows totaling $248,880.00).
- **Receipt Count**: COUNT(`receipt_id`) from `receipts` (network volume 22,399 receipts totaling $263,248.00; avg ticket $11.75).
- **Inventory on Hand**: Current balance from `fr_f12_daily_inventory` (6 tracked items daily across 27 days = 162 rows).
- **Settlement Net Payout**: Gross card transactions (`cardproc_transactions` avg ticket $13.26) minus processing fees (`cardproc_fees` avg $112.50/batch) and third-party adjustments (`dd_adjustments` avg -$1.47; `ue_disputes` avg -$1.54).

## 3. Status Encodings

| Stored value | Meaning | Included in settlement |
| --- | --- | --- |
| `ACTIVE` | Franchise agreement in force since 2026-01-15 (12 agreements) | Yes |
| `SETTLED` | Processed card settlements in `card_settlements` (224 rows, $5,631.20) | Yes |
| `POSTED` | Daily sales reports finalized in `fr_f12_daily_sales` (27 rows) | Yes |
| `VOID` | Voided receipts in `receipt_voids` (414 rows network-wide) | No |

## 4. Reporting Caveats

- `franchise_daily_sales_reports` and `fr_f12_daily_sales` cover up to 2026-08-27; sales for 2026-08-28 are cut off at 17:00:00 simulation time.
- Central table `franchise_weekly_packs` contains 0 rows; queries must read directly from franchisee table `fr_f12_weekly_pack` (4 rows).
- Third-party delivery delivery reconciliations post weekly on Wednesdays (`ext_dd_reconciliation_20260826` and `ext_ue_reconciliation_20260826`).
- Central `royalty_statement_lines` contains 0 rows; royalty base amounts derive from daily reports, not invoice schedule lines.