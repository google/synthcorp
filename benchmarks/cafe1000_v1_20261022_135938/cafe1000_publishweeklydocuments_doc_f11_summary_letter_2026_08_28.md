# Franchisee f11 Weekly Pack Summary Reference

Operational reference for franchisee `f11` weekly performance, settlement, and compliance for the cycle ending 2026-08-28 18:00:00.

## Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Franchisee summary bundle stored in `fr_f11_weekly_pack` (4 rows generated). |
| Daily Sales Report | Daily POS roll-up in `fr_f11_daily_sales` (27 rows, $1,598.00 gross revenue). |
| Royalty Base | Net sales qualifying for fees under `franchise_agreements` (dated 2026-01-15). |
| Daily Inventory Position | SKU tracking entries in `fr_f11_daily_inventory` (162 rows, 2026-08-01 to 2026-08-27). |

## Metric Formulas

- **Weekly Net Sales** = SUM(`net_amount`) from `fr_f11_daily_sales`; f11 totals $1,598.00 across 27 reporting dates with an average ticket of $59.19.
- **Royalty Assessment** = `royalty_base` × agreement rate, aggregated in `franchise_royalty_summary` (48 records network-wide, $248,880.00 total, $5,185.00 average).
- **Daily Labor Allocation** = SUM(`labor_hours`) from `fr_f11_daily_labor` (27 rows logged between 2026-08-01 and 2026-08-27).
- **Card Settlement Volume** = SUM(`settlement_amount`) from `card_settlements` (224 transactions, $5,631.20 gross, $25.14 average).

## Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `COMPLETED` | Fully processed and tendered transaction | Yes |
| `VOIDED` | Cancelled line or ticket prior to finalization | No |
| `REFUNDED` | Reversed transaction posted to `refunds` | No |
| `PENDING` | Open draft batch awaiting weekly reconciliation | No |

## Reporting Caveats

- Central `franchise_weekly_packs` contains 0 rows; weekly packs must be queried directly from `fr_f11_weekly_pack`.
- Simulation cutoff timestamp is 2026-08-28 17:00:00; activity between 17:00:00 and 18:00:00 on 2026-08-28 is not present in daily feeds.
- Baseline tables `royalty_statements`, `ext_royalty_statements_july`, and `tmp_royalty_recalc_july` each contain 12 records with $0.00 revenue.
- Network compliance verification runs against `view_weekly_franchise_compliance_2026_08_28` containing 324 records across all 12 franchisees.