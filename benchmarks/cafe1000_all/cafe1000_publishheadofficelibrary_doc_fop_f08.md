# Franchise Onboarding Pack — Store f08 Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| Territory Charter | Geographic operating zone in `franchise_territories` assigned under the 12 system franchise agreements. |
| Replenishment Account | Store supply billing profile in `wholesale_accounts` (40 network accounts across 3 wholesale price tiers). |
| POS Terminal Sync | Local register profile in `pos_terminal_configs` (18 total network terminals across 2 software versions). |
| Initial Order | Opening supply requisition in `purchase_orders` (16 network opening orders, $4,520.00 total volume). |

## Bespoke Metrics and Thresholds

- **Wholesale Order Fill Rate** = fulfilled units ÷ requested units from `purchase_order_lines` (48 total lines, $97.20 gross value); 100% threshold required before handover.
- **Average Opening Order Value** = SUM(`purchase_orders.total_amount`) ÷ COUNT(`purchase_orders.order_id`); fixed baseline is $282.50 across 16 initial orders.
- **Insurance Coverage Minimum** = `insurance_policies.coverage_amount`; baseline average is $3,750,000.00 per policy across 6 active policies ($22,500,000.00 portfolio total).
- **POS Catalog SKU Parity** = active POS line items ÷ `products` catalog count; must match all 40 active products across 3 price lists ($7,260.00 item inventory baseline).

## Status Encodings

| Stored value | Meaning | Onboarding Valid |
| --- | --- | --- |
| `ACTIVE` | Agreement executed in `franchise_agreements` (effective 2026-01-15). | Yes |
| `CONFIGURED` | Terminal record linked in `pos_terminal_configs` to `registers`. | Yes |
| `PENDING_DELIVERY` | DC allocation staged in `dc_inventory` (40 inventory records, 120 bins). | No |
| `BOUND` | Required franchise policy confirmed in `insurance_policies`. | Yes |

## Reporting Caveats

- Store f08 operates in `America/Los_Angeles`; POS export batches and terminal synchronization timestamps evaluate strictly against Pacific local time.
- All 12 franchise agreements across 12 territories share a single base execution date of 2026-01-15.
- Central replenishment routes out of 1 `dc_locations` site (6 zones, 120 bins) served by 3 delivery routes, 8 route stops, and 4 fleet vehicles.
- Operating licenses must align with `permits_licenses` records dated 2026-01-01 (16 network permits active).