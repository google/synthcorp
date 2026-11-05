# Franchise Onboarding Pack: Store F12 Setup & Charter

## Terminology

| Term | Definition |
| --- | --- |
| Store F12 Pack | Final onboarding configuration (item 12 of 12) for franchisee store f12 (`franchisees` count: 12). |
| Territory Charter | Exclusivity polygon recorded in `franchise_territories` (12 total rows across 6 districts). |
| Replenishment Account | Store ordering account in `wholesale_accounts` (40 network accounts) fulfilled via DC 1 (`dc_locations`: 1, `dc_zones`: 6, `dc_bins`: 120). |
| POS Sync Terminal | Workstation record in `pos_terminal_configs` (18 network terminal profiles) paired with `registers` (18 active rows). |

## Setup Metrics and Thresholds

- **Wholesale Price Coverage** = COUNT(`price_list_items.price`) across 3 `price_lists` and 40 `products`. Threshold is exactly 120 items totaling $7,260.00 (average $60.50 per line).
- **Storage Par Density** = COUNT(`par_levels.par_quantity`) ÷ COUNT(`storage_locations.location_id`). Must equal 10.0 par rules per storage area (320 par levels across 32 storage locations).
- **POS Register Coverage** = COUNT(`registers.register_id`) ÷ COUNT(`stores.store_id`). Currently 18 registers across 20 stores (0.90 ratio); store f12 setup requires provisioning to clear the 2-register deficit.
- **Agreement Active Inception** = MIN(`franchise_agreements.start_date`). Fixed at `2026-01-15` across all 12 franchise agreement records.

## Reporting Caveats

- Store operational timezone is strictly `America/Los_Angeles` across all 20 `stores`; do not shift transaction dates to UTC when calculating onboarding milestones.
- Although 12 franchise agreements and 12 territories exist, only 18 registers and 18 POS terminal configs are initialized across the 20 store properties.
- Purchase order history records 16 corporate orders ($4,520.00 gross across 48 lines) dated `2026-08-01`, but `store_replenishment_orders` and `goods_receipts` remain at 0 rows.
- POS ingestion raw tables (`pos_tickets_raw`, `pos_sync_errors`, `pos_export_batches`) and `daily_sales_summary` hold 0 rows as of `2026-08-01 05:00:00`; queries joining sales fact tables return empty results.