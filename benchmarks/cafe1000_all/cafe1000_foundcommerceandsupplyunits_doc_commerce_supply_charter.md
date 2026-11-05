# Commercial, Logistics and Store Operations Charter

## 1. Terminology

| Term | Definition |
| --- | --- |
| E-commerce subscription model | Direct-to-consumer recurring ordering targeting 1,200 initial active subscribers. |
| DC replenishment | Distribution center fulfillment to franchise stores at a 0.08 cost-plus rate. |
| Delivery route schedules | Fixed distribution transit cycles operating on Mon, Wed, Fri. |
| Catalog provisioning | Master retail coffee and merchandise assortment allocated across 24 SKUs. |

## 2. Bespoke Metric Formulas and Thresholds

- **Monthly Subscription Churn Rate** = Cancelled subscriptions ÷ Active subscriptions at period start; baseline target threshold is 0.03.
- **Franchise Replenishment Cost** = DC base inventory cost × (1 + 0.08 cost-plus rate) across 12 franchisees.
- **Property Lease Obligation** = SUM(`amount`) in `properties`; recorded at $45,350.00 gross across 26 properties (average ticket $1,744.23; lease window 2025-01-01 to 2026-01-01).
- **Gift Card Transaction Baseline** = SUM(`amount`) in `gift_card_transactions`; recorded at $18,225.00 across 480 transactions (average ticket $37.97).

## 3. Reporting Caveats

- As of 2026-08-01 01:00:00, tables `subscription_plans`, `subscriptions`, `dc_inventory`, `delivery_routes`, and `store_replenishment_orders` contain 0 rows.
- All 12 `franchise_agreements` reflect effective date 2026-01-15, and all 20 `stores` operate under timezone America/Los_Angeles.
- Retail food and beverage catalog provisioning currently consists of 16 `menu_items` ($69.50 gross, $4.34 average ticket) and 8 `modifier_options` ($6.30 gross, $0.79 average ticket).
- Database contains 4 total executed transactions; all 800 `loyalty_members` and 480 `gift_cards` share timestamp date 2026-08-01.