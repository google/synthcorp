# HACCP Food Safety and Product Recall Procedure

## 1. Terminology

| Term | Definition |
| --- | --- |
| CCP Excursion | Temperature breach recorded in `temperature_excursions` outside mandatory 34°F–41°F refrigeration bounds. |
| Recall Notice | Traceability mandate in `recall_notices` isolating compromised lots across DC and store inventory. |
| Lot Lineage | Upstream linkage matching `green_coffee_lots` and `purchase_order_lines` to store replenishment. |
| Allergen Declaration | Formulation profile within `product_specifications` cataloging mandatory food allergens. |

## 2. Metrics

- **Excursion Duration** = `TIMESTAMPDIFF(MINUTE, excursion_start, resolved_at)` from `temperature_excursions`; excursion > 120 minutes mandates disposal.
- **Traceability Isolation Rate** = `COUNT(DISTINCT store_id)` quarantined ÷ `COUNT(DISTINCT store_id)` allocated lot; must reach 100.0%.
- **Certification Renewal Horizon** = `DATEDIFF(expiry_date, '2026-08-01')` using `supplier_certifications`; < 30 days triggers supplier block.

## 3. Status Encodings

| Stored value | Meaning | Counts toward open issue |
| --- | --- | --- |
| `CLASS_I` | High health risk; immediate recall and disposal order. | Yes |
| `CLASS_II` | Remote or temporary reversible hazard. | Yes |
| `CLASS_III` | Regulatory non-compliance without direct hazard. | No |
| `OPEN` | Investigation or remediation in progress. | Yes |
| `RESOLVED` | Corrective action confirmed and sign-off completed. | No |

## 4. Reporting Caveats

- As of simulation timestamp 2026-08-01 05:00:00, `recall_notices`, `recall_actions`, `allergen_declarations`, `temperature_readings`, and `temperature_excursions` contain 0 records.
- All 8 `supplier_certifications` records share an expiration date of 2027-08-01.
- HACCP walk-in monitoring governs 32 `storage_locations` mapped to 120 `equipment` units registered on 2026-07-15.
- Active lot tracing references 4 `green_coffee_lots` (dated 2026-07-25 to 2026-07-28) tied across 16 `purchase_orders` and 48 `purchase_order_lines`.