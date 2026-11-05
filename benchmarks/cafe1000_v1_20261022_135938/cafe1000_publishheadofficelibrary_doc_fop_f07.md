# Franchise Onboarding Pack: Store f07 Charter & Setup

## 1. Terminology

| Term | Definition |
| --- | --- |
| Territory Charter | Assigned geographical boundary defined in `franchise_territories` tied to `franchise_agreements` dated 2026-01-15. |
| Replenishment Account | Store account mapped to `wholesale_accounts` supplying items from the single central distribution facility (`dc_locations` = 1). |
| POS Sync Config | Terminal-to-store hardware pairing linking `registers` to `pos_terminal_configs` across 2 available software versions. |
| Par Level Assignment | Baseline stock replenishment quota configured across 32 `storage_locations` via `par_levels`. |

## 2. Bespoke Metrics & Thresholds

- **Replenishment Reorder Point**: Triggered when `dc_inventory.quantity_on_hand` <= `par_levels.reorder_point` across all 320 tracked SKU locations.
- **Initial Fulfillment Rate**: (`purchase_order_lines.quantity_shipped` ÷ `purchase_order_lines.quantity_ordered`) × 100; tracked against initial PO limits (target: 100%, total cohort PO budget $4,520.00 across 16 orders).
- **POS Heartbeat Sync Latency**: `pos_device_heartbeats.received_at` − `pos_device_heartbeats.sent_at`; threshold <= 120 seconds, evaluated against simulation timestamp `2026-08-01 05:00:00`.
- **Territory Exclusivity Breach**: SUM(`receipts.receipt_id`) where transaction origin is flagged outside assigned `franchise_territories` boundaries; threshold = 0.

## 3. Status Encodings

| Stored value | Meaning | Active for operations |
| --- | --- | --- |
| `ACTIVE` | Agreement executed, store hardware synced, replenishment operational. | Yes |
| `PENDING_CONFIG` | Franchise agreement signed (2026-01-15); POS terminals unlinked. | No |
| `SUSPENDED` | Supply replenishment account locked; DC order generation blocked. | No |
| `TERMINATED` | Franchise territory charter revoked; agreements de-listed. | No |

## 4. Reporting Caveats

- Operating hours and timestamps operate strictly under timezone `America/Los_Angeles`; cross-store analysis must not shift offsets.
- Exactly 18 `registers` and 18 `pos_terminal_configs` exist across the 20 `stores`; 2 locations lack assigned terminal infrastructure.
- All 12 `franchise_agreements` share a synchronized execution date of `2026-01-15`; cohort comparisons cannot stagger onboarding baselines.
- Wholesale replenishment orders reference 3 distinct `wholesale_price_tiers` and 3 `price_zones`; pricing queries must join through `price_list_items` (120 rows).