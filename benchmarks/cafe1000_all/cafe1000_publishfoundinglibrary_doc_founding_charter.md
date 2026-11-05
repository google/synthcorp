# Roast & Ritual (cafe1000) — Operational Reference

Simulation timestamp 2026-08-01 04:00:00: 1 company, 2 brands, 3 regions, 6 districts, 20 stores, 12 franchisees, and 58 total executed transactions.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Franchise Territory | Exclusive operational boundary tied to one of 12 agreements executed on 2026-01-15. |
| Roast Profile | Certified development parameter for roastery operations; spans 6 profiles from 0.14 to 0.22. |
| Wholesale Tier | Commercial account pricing tier (`wholesale_price_tiers` = 3) governing 40 wholesale accounts. |
| Price Zone | Regional catalog variant (`price_zones` = 3) pricing 120 items across 3 price lists. |

## 2. Bespoke Metrics & Thresholds

- **Average Property Lease Cost** = SUM(`properties.lease_amount`) ÷ COUNT(`properties.id`). Baseline average is $1,744.23 across 26 properties ($45,350.00 total).
- **Wholesale Catalog Line Value** = SUM(`price_list_items.price`) ÷ COUNT(`price_list_items.id`). Baseline average is $60.50 across 120 price list items ($7,260.00 total).
- **Purchase Order Value** = SUM(`purchase_orders.total_amount`) ÷ COUNT(`purchase_orders.id`). Average commitment is $282.50 across 16 purchase orders ($4,520.00 total).
- **Gift Card Load Baseline** = SUM(`gift_card_transactions.amount`) ÷ COUNT(`gift_card_transactions.id`). Average transaction is $37.97 across 480 transactions ($18,225.00 total).

## 3. Status Encodings & Operational Classifications

| Stored value | Meaning | Counts toward active network |
| --- | --- | --- |
| `America/Los_Angeles` | Store operational timezone across all 20 retail locations. | Yes |
| `2026-01-15` | Contract effective execution date for 12 franchise agreements. | Yes |
| `2026-08-01` | System genesis date for gift cards, PO commitments, and 800 loyalty members. | Yes |
| `2026-08-31` | Due date for scheduled loan repayments ($15,000.00 across 2 schedules). | No |

## 4. Reporting Caveats

- All 20 stores report exclusively under `America/Los_Angeles`; cross-timezone conversions are unnecessary for daily retail rollup.
- Store-level POS `receipts`, `receipt_lines`, and `register_sessions` currently contain 0 rows; sales figures cannot be queried from register logs.
- Roastery raw materials consist of 4 green coffee lots received between 2026-07-25 and 2026-07-28; `roast_batches` holds 0 rows.
- Central distribution operates 1 DC location with 6 zones and 40 inventory rows; store replenishment orders (`store_replenishment_orders`) contain 0 rows.