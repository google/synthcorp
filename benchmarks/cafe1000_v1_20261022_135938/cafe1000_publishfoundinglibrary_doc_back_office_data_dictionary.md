# Back-Office POS & Operational Data Dictionary

Simulation snapshot 2026-08-01 04:00:00: 20 stores (America/Los_Angeles), 18 registers, 16 active menu items, 800 loyalty members, and 480 gift card transactions.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register | Physical point-of-sale device in `registers` mapped 1:1 to `pos_terminal_configs` (18 configured across 20 stores). |
| Menu Line | Parent operational category in `menu_lines` (4 total) grouping sellable entries in `menu_items`. |
| Modifier Option | Product customization item in `modifier_options` (8 total) linked across 3 `modifier_groups`. |
| Loyalty Member | Registered customer identity in `loyalty_members` (800 rows) tracking point accruals in `loyalty_point_ledger`. |

## 2. Metrics

- **Average Menu Item Price** = SUM(`menu_items.price`) ÷ COUNT(`menu_items.item_id`). Current baseline is $4.34 across 16 items ($69.50 gross amount).
- **Average Modifier Surcharge** = SUM(`modifier_options.price_adjustment`) ÷ COUNT(`modifier_options.id`). Current baseline is $0.79 across 8 options ($6.30 gross amount).
- **Average Gift Card Transaction** = SUM(`gift_card_transactions.amount`) ÷ COUNT(`gift_card_transactions.id`). Current baseline is $37.97 across 480 transactions ($18,225.00 gross value).
- **Historical Price Baseline** = SUM(`menu_item_price_history.price`) ÷ COUNT(`menu_item_price_history.id`). Tracks at $8.50 across 16 records ($136.00 gross amount).

## 3. Classification Encodings

| Stored Entity | Tier / Group Count | Meaning | Active Records |
| --- | --- | --- | --- |
| `loyalty_tiers` | 3 tiers | Customer status classifications for point accumulation rules | 800 members |
| `menu_lines` | 4 categories | Menu classification groupings partitioning available offerings | 16 menu items |
| `modifier_groups` | 3 groups | Structural groupings governing the 8 distinct add-on selections | 8 options |
| `registers` | 18 terminals | Operational hardware terminals configured across store units | 18 terminal configs |

## 4. Reporting Caveats

- POS execution tables `receipts`, `receipt_lines`, `receipt_payments`, `receipt_voids`, and `register_sessions` hold 0 rows as of 2026-08-01 04:00:00.
- POS terminal allocation is incomplete: exactly 18 `registers` exist for 20 `stores`, leaving 2 stores without configured registers.
- All 800 `loyalty_members` share a registration date of 2026-08-01 and map 1:1 to 800 initial rows in `loyalty_point_ledger`.
- Stored `gift_cards` (480 rows) and `gift_card_transactions` (480 rows) are constrained entirely to the 2026-08-01 operational date.