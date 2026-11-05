# Regional Hierarchy & Operational Structure Reference

## 1. Regional Terminology

| Term | Definition |
| --- | --- |
| Region | Top-tier operational territory; exactly 3 defined (`Pacific Northwest`, `Northern California`, `Southern California`). |
| District | Mid-tier administrative cluster; exactly 6 districts allocated across the 3 operational regions. |
| Franchise Territory | Contractual operational zone; 12 active territories bound 1:1 to 12 franchise agreements. |
| Operating Store | Physical retail footprint; 20 locations mapped across the 6 administrative districts. |

## 2. Regional Metrics & Formulas

- **District Span** = COUNT(`stores.store_id`) ÷ COUNT(`districts.district_id`) per region; baseline targets an even distribution across the 6 districts.
- **Territory Coverage Rate** = COUNT(`franchise_territories.territory_id`) ÷ COUNT(`franchisees.franchisee_id`); strictly 1.0 (12 territories across 12 franchisees).
- **Site Pipeline Overhead** = COUNT(`properties.property_id`) − COUNT(`stores.store_id`); measures surplus parcels (exactly 6 excess properties across 26 leases).

## 3. Geographic Encodings

| Stored Value | Administrative Level | Operating Scope | Counts in Store Aggregates |
| --- | --- | --- | --- |
| `Pacific Northwest` | Region | 2 Districts, Regional Territory | Yes |
| `Northern California` | Region | 2 Districts, Regional Territory | Yes |
| `Southern California` | Region | 2 Districts, Regional Territory | Yes |
| `America/Los_Angeles` | Store Timezone | All 20 Store Locations | Yes |

## 4. Reporting Caveats

- All 20 operational `stores` record timestamps strictly in `America/Los_Angeles`; do not offset Pacific Northwest locations into alternative zones.
- Property records (26 `properties`, 26 `leases`, 4 `landlords`) exceed store counts (20 `stores`); 6 properties represent non-store leaseholds.
- All 12 `franchise_agreements` carry the identical start date `2026-01-15`; cohort comparisons cannot separate franchise inception dates.
- Logistics are routed centrally from 1 distribution center (`dc_locations`) across 6 `dc_zones`, 4 `fleet_vehicles`, and 3 `delivery_routes` servicing 8 `route_stops`.