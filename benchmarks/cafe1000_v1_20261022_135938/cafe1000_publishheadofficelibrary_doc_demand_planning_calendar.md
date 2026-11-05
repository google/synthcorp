# Demand Planning Calendar & Roasting Schedules

Operational calendar rules for procurement cutoffs, green coffee lot rotation, and roasting batches across 20 stores and 1 distribution center.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Procurement Cutoff | Cutoff deadline on 2026-08-01 generating purchase orders across 6 registered suppliers. |
| Roast Profile Band | Target weight loss factor range [0.14, 0.22] configured across 6 master roast profiles. |
| Origin Lot Rotation | Sourcing rotation cycle managing the 4 green coffee lots landed between 2026-07-25 and 2026-07-28. |
| Par Level Minimum | Store stocking floor established across 320 par level configurations in 32 storage locations. |

## 2. Metric Formulas & Thresholds

- **Total Procurement Spend** = SUM(`purchase_orders.total_amount`). Baseline cutoff sum is $4,520.00 across 16 purchase orders (mean: $282.50).
- **Line Unit Price Average** = SUM(`purchase_order_lines.line_total`) ÷ COUNT(`purchase_order_lines.id`). Evaluates to $2.02 across 48 lines ($97.20 gross value).
- **Roast Loss Factor** = Decimal value in `roast_profiles`; must remain within [0.14, 0.22].
- **DC Inventory Par Fill** = SUM(`dc_inventory.on_hand_qty`) across 40 inventory rows stored in 120 DC bins.

## 3. Tier & Status Encodings

| Stored value | Meaning | Counts toward planning |
| --- | --- | --- |
| `wholesale_price_tiers` | Tiered pricing rules applied to 40 wholesale accounts (3 tiers) | Yes |
| `price_zones` | Geographic pricing structures covering retail store networks (3 zones) | Yes |
| `price_lists` | Active baseline pricing matrices (3 price lists, 120 line items) | Yes |

## 4. Reporting Caveats

- Production planning tables `demand_forecasts`, `forecast_versions`, `roast_schedules`, and `roast_batches` contain 0 rows as of 2026-08-01 05:00:00.
- All 16 purchase orders were generated on 2026-08-01; no replenishment orders exist prior to this date.
- Warehouse distribution is isolated to 1 DC location, 6 DC zones, 4 fleet vehicles, 3 delivery routes, and 8 route stops.
- Roasting raw material calculations must reference only the 4 recorded green coffee lots from arrival dates 2026-07-25 through 2026-07-28.