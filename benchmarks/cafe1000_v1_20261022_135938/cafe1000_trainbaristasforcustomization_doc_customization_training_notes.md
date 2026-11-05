# Drink Customization Training Notes & SOP

Standard operational guidelines for plant-based milk alternatives, steam segregation, and POS modifier handling across all company-operated and franchise stores.

## Terminology

| Term | Definition |
| --- | --- |
| Dairy Alternative | Plant-based milk substitute (specifically oat milk or soy milk). |
| Dedicated Pitcher | Color-coded steaming pitcher segregated strictly for non-dairy milk steaming. |
| Wand Purge | Full steam burst and sanitization wipe protocol executed immediately after each beverage build. |
| Modifier Option | Stored customization choice tied to a parent line item in `modifier_options`. |

## Metrics & Pricing Rules

- **Dairy Alternative Upcharge** = Exactly `$0.75` added to item price when oat milk or soy milk is selected; reads `modifier_options.price`.
- **Modifier Gross Revenue** = SUM(`receipt_line_modifiers.modifier_price`), tracking all customizations across 8,645 rows ($6,802.00 total, average $0.79).
- **POS Modifier Item Coverage** = COUNT(`pos_modifiers_raw.modifier_id`) across 7,333 raw POS lines totaling $5,780.75.
- **Beverage Modifier Line Ratio** = Count of modifier records in `receipt_line_modifiers` (8,645) divided by total drink items in `receipt_lines` (11,646).

## Modifier & Option Encodings

| Stored value | Meaning | Standard upcharge | Counts toward sales |
| --- | --- | --- | --- |
| Oat Milk | Plant-based oat milk substitution | $0.75 | Yes |
| Soy Milk | Plant-based soy milk substitution | $0.75 | Yes |
| Whole / Skim Milk | Standard dairy milk build | $0.00 | Yes |
| Sugar-Free / Syrup | Flavored syrup modifier options | $0.50–$0.80 | Yes |

*Note: Database maintains 3 `modifier_groups` and 8 active `modifier_options` across 16 `menu_items`.*

## Reporting Caveats

- `receipt_line_modifiers` contains 8,645 rows while `pos_modifiers_raw` contains 7,333 rows due to the raw POS ingestion lag between 2026-08-01 and 2026-08-06.
- In `modifier_options` (8 rows, gross sum $6.30, avg $0.79), non-dairy alternatives map strictly to the $0.75 upcharge tier.
- Do not compute alternative milk surcharges from `online_order_items` directly; join via `receipt_line_modifiers` to isolate the $0.75 fee from base item unit cost.
- POS sync failures (`pos_sync_errors` = 2) must be excluded when reconciling raw POS modifiers against in-store receipts.