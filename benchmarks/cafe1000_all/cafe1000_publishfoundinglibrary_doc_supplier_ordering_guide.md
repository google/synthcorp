# Supplier Ordering Guide Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Par Level | Reorder trigger threshold defined in `par_levels` (320 rows across 32 storage locations). |
| Catalog Item | Active procurement unit defined in `supplier_price_lists` (40 rows across 40 ingredients). |
| Purchase Order | Committed procurement document in `purchase_orders` (16 orders, 48 total lines). |
| Green Coffee Lot | Tracked raw bean shipment recorded in `green_coffee_lots` (4 lots dated 2026-07-25 to 2026-07-28). |

## 2. Procurement Metrics & Thresholds

- **Order Value**: SUM(`purchase_orders.total_amount`) across all 16 POs equals $4,520.00 (average $282.50 per order on 2026-08-01).
- **Line Item Cost**: `purchase_order_lines.unit_price` across 48 lines totals $97.20 (average $2.02 per unit).
- **Vendor Catalog Pricing**: `supplier_price_lists.unit_price` across 40 mapped ingredients totals $820.00 (average $20.50).
- **Replenishment Trigger**: Inventory falls below `par_levels.par_quantity` for any of the 40 raw ingredients across 32 `storage_locations`.

## 3. Vendor Category Encodings

| Stored Category | Sourcing Scope | Approved Active Suppliers |
| --- | --- | --- |
| `GREEN_COFFEE` | Raw beans in `green_coffee_lots` (4 active lots) | Yes (Counted) |
| `DAIRY` | Fresh milk and dairy bases mapped in `ingredients` | Yes (Counted) |
| `PASTRY` | Fresh bakery and pastry products for daily delivery | Yes (Counted) |
| `SYRUP` | Flavor syrups and recipe components (43 components) | Yes (Counted) |

*Note: Sourcing pool is strictly limited to 6 contracted `suppliers`, 6 `supplier_contacts`, and 8 `supplier_certifications`.*

## 4. Reporting Caveats

- All 16 `purchase_orders` carry creation dates of 2026-08-01; no prior purchase history exists in the schema.
- `goods_receipts` and `goods_receipt_lines` contain 0 rows; receiving inspection compliance cannot be joined through receiving tables.
- All 8 records in `supplier_certifications` expire uniformly on 2027-08-01.
- Outbound DC replenishment operates via 1 distribution center (`dc_locations`), 6 `dc_zones`, 120 `dc_bins`, 3 `delivery_routes`, 8 `route_stops`, and 4 `fleet_vehicles`.