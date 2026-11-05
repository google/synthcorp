# Cafe 1000 — Sustainability & ESG Policy Reference

Operational ESG guidelines for compostable packaging, spent coffee grounds (SCG) waste diversion, and green coffee fair trade sourcing across 20 stores as of 2026-08-01 05:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Spent Coffee Grounds (SCG) | Wet post-extraction brewing waste separated for agricultural or organic composting. |
| Certified Green Lot | Unroasted coffee linked to a valid credential in `supplier_certifications`. |
| Compostable Ware | Single-use service packaging meeting ASTM D6400 in `product_specifications`. |
| Carbon Factor | CO2 equivalent multiplier per activity unit maintained in `carbon_factors`. |

## 2. Bespoke Metrics & Thresholds

- **Fair Trade Sourcing Compliance** = SUM(`lot_weight`) in `green_coffee_lots` with certified supplier ÷ SUM(`lot_weight`) across all 4 lots; target ≥ 0.80.
- **Packaging Compostability Ratio** = COUNT(items where `is_compostable = 1`) ÷ COUNT(`product_specifications` total 16 rows); target = 1.00.
- **SCG Diversion Rate** = SUM(`diverted_weight`) ÷ SUM(`total_waste_weight`) across all 20 `stores`; quarterly operational target ≥ 0.70.
- **Store Energy Emissions** = SUM(`energy_readings.kwh` × `carbon_factors.factor_value`) across all 20 `energy_meters`; evaluated monthly against standard factor tables.

## 3. Classification Encodings

| Stored value | Meaning | Counts toward target |
| --- | --- | --- |
| `FAIR_TRADE` | Fair Trade certified green bean sourcing lot. | Yes |
| `ORGANIC` | Certified organic green coffee input. | Yes |
| `CONVENTIONAL` | Non-certified commodity coffee supply. | No |
| `COMPOSTABLE` | BPI-certified packaging meeting commercial compost standards. | Yes |

## 4. Reporting Caveats

- `waste_streams`, `waste_pickups`, and `waste_log` contain 0 rows; store-level waste diversion cannot be queried from transactional tables.
- `carbon_ledger` and `sustainability_targets` contain 0 rows; emissions reporting must compute values on-the-fly using the 6 `carbon_factors` rows.
- All 8 active records in `supplier_certifications` carry an expiration date of 2027-08-01.
- Sourcing queries evaluate exactly 4 rows in `green_coffee_lots` received between 2026-07-25 and 2026-07-28 across 6 registered `suppliers`.