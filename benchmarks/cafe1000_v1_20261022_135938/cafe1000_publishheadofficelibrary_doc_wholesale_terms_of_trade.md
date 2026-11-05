# Wholesale Terms of Trade — Reference Guide

Operational configuration as of 2026-08-01 05:00:00 across 40 wholesale accounts, 3 price tiers, and 40 master commercial contracts.

## 1. Wholesale Terminology

| Term | Definition |
| --- | --- |
| Wholesale Account | Commercial buying partner recorded in `wholesale_accounts` (40 accounts). |
| Pricing Band | Standard volume discount tier governed by `wholesale_price_tiers` (3 tiers). |
| Net 30 Window | Payment settlement period expiring exactly 30 calendar days after invoice generation. |
| Master Contract | Legal trade commitment captured in `contracts` with corresponding `contract_clauses` (40 rows). |

## 2. Formulas and Commercial Thresholds

- **Settlement Due Date** = `wholesale_invoices.invoice_date` + INTERVAL '30 days'. Net 30 default applies across all 40 master contracts.
- **Credit Exposure** = SUM(`unpaid_balance`) / `credit_limit` from `wholesale_accounts`. Accounts exceeding 1.00 trigger fulfillment holds.
- **Line Item Pricing** = Resolved via `price_list_items.price` (120 rows across 3 `price_lists`, mean list item amount $60.50).
- **Roast Profile Shrinkage** = Roast profile yield adjustment factor between 0.14 and 0.22 across 6 active profiles in `roast_profiles`.

## 3. Pricing Band Encodings

| Stored Band | Meaning | Active Accounts |
| --- | --- | --- |
| `Tier 1` | Base volume band; standard wholesale rate across 3 `price_lists`. | Active (1 of 3 tiers) |
| `Tier 2` | Mid-tier volume commitment with discounted base schedule. | Active (1 of 3 tiers) |
| `Tier 3` | Enterprise / high-volume discount band. | Active (1 of 3 tiers) |

## 4. Reporting Caveats

- As of simulation timestamp 2026-08-01 05:00:00, `wholesale_orders`, `wholesale_order_lines`, `wholesale_shipments`, and `wholesale_invoices` contain 0 rows.
- Master contracts are fully established (`contracts`, `contract_parties`, and `contract_clauses` each have 40 rows, earliest/latest timestamp 2026-08-01 02:00:00).
- Distribution is mapped through 1 distribution center (`dc_locations`), 3 `delivery_routes`, and 8 `route_stops` with 4 `fleet_vehicles`.
- Green bean sourcing dependencies currently track 4 lots in `green_coffee_lots` received between 2026-07-25 and 2026-07-28.