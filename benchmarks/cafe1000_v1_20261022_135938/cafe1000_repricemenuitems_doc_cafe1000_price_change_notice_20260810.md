# Price Change Notice — Reference Note (2026-08-10)

## Terminology

| Term | Definition |
| --- | --- |
| Price Cutover | Scheduled activation at 2026-08-10 05:00:00 applying approved base adjustments across all registers. |
| Price Zone | Regional rate tier defined in `price_zones` (3 zones mapped to 3 active `price_lists`). |
| Reprice Staging | Staged adjustments in `tmp_menu_reprice_20260810` (6 rows, $21.25 sum, $3.54 average). |
| Menu History Cutover | Creation of new version rows in `menu_item_price_history` (expanding table from 16 to 22 rows). |

## Bespoke Metric Formulas and Thresholds

- **Updated Menu Item Price** = `menu_items.base_price` + 0.25 applied strictly to the 6 target items staged in `tmp_menu_reprice_20260810`.
- **Price Zone Multiplier Rate** = SUM(`price_list_items.price`) across all 120 zone items; evaluated against the 3 active records in `price_lists`.
- **Sync Discrepancy** = `pos_menu_raw.price` − `menu_items.base_price`; target threshold is exactly $0.00 following register synchronization.

## Status Encodings

| Stored value | Meaning | Counts toward active pricing |
| --- | --- | --- |
| `APPROVED` | Authorized change in `price_change_requests` (1 row recorded). | Yes |
| `ACTIVE` | Current valid pricing in `price_lists` and `price_list_items` (120 rows). | Yes |
| `SUPERSEDED` | Retired pricing entry retained in `menu_item_price_history` (16 legacy rows). | No |
| `SYNC_ERROR` | Terminal failure state captured in `pos_sync_errors` (3 rows logged). | No |

## Reporting Caveats

- Receipts settled prior to 2026-08-10 05:00:00 must join `menu_item_price_history` rather than `menu_items.base_price` to prevent artificial margin restatements.
- Exactly 6 of 16 menu items receive the +$0.25 increment; the remaining 10 items maintain unchanged baseline pricing.
- Multi-channel delivery orders mapped through `dim_channel` must pull from the active `price_list_items` partition for the store's designated price zone.
- POS synchronization issues must be audited via `pos_sync_errors` (3 rows logged); terminals with errors require manual cache purge.