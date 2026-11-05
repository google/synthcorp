# Master Store Code Register (doc_cafe1000_store_code_register)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Company Store | Corporate-operated retail unit prefixed `s` (`s01`–`s08`). |
| Franchise Store | Operator-owned licensed retail unit prefixed `f` (`f01`–`f12`). |
| Pipeline Location | Signed commercial property lease (`s09`–`s14`) prior to store commissioning. |
| Store Base | All active retail outlets recorded in `stores` (20 rows total). |

## 2. Store Metrics

- **Active Store Count** = COUNT(`store_id`) from `stores`; strictly evaluates to 20 locations (8 company, 12 franchise).
- **Lease Property Footprint** = COUNT(`property_id`) from `properties`; totals 26 properties ($45,350.00 total gross commitment, average $1,744.23).
- **POS Register Ratio** = COUNT(`register_id`) from `registers` / COUNT(`store_id`) from `stores`; evaluates to 18 registers across 20 stores (0.90 per store).
- **Franchise Agreement Coverage** = COUNT(`agreement_id`) from `franchise_agreements` / active franchise stores; exactly 12 agreements for 12 stores (1.00 ratio).

## 3. Store Code Encodings

| Stored Code Range | Store Category | Operating Entity | Active in `stores` Table |
| --- | --- | --- | --- |
| `s01`–`s08` | Company Store | Velvet Roast Corporate | Yes (8 rows) |
| `f01`–`f12` | Franchise Store | Independent Franchisees (12 entities) | Yes (12 rows) |
| `s09`–`s14` | Pipeline Lease Location | Future Company Expansion | No (0 rows in `stores`, 6 in `properties`) |

## 4. Reporting Caveats

- Pipeline locations `s09`–`s14` exist in `properties` (26 rows) and `leases` (26 rows, effective 2025-01-01 to 2026-01-01) but must be excluded from retail sales queries until populated in `stores`.
- Each franchise store (`f01`–`f12`) links to exactly one record in `franchisees`, `franchise_territories`, and `franchise_agreements` (executed 2026-01-15).
- Register hardware counts total 18 in `registers`; pipeline sites (`s09`–`s14`) have zero configured terminals.
- All store records evaluate under timezone `America/Los_Angeles`.