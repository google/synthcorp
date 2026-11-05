# Cafe1000 — E-Commerce & Subscription Terms Reference

Operational baseline as of 2026-08-01 05:00:00: 1,200 web customers, 1,200 subscriptions across 3 subscription plans, and 58 executed platform transactions.

## 1. Terminology

| Term | Definition |
| --- | --- |
| `web_customers` | Registered digital commerce profile accounts (count: 1,200). |
| `subscriptions` | Recurring coffee club memberships linked to web customers (count: 1,200). |
| `subscription_plans` | Standard product tier definitions (count: 3; total base catalog value: $59.00). |
| Recurring Cadence | Frequency cycle for coffee bean replenishment and automated billing. |

## 2. Metric Formulas & Thresholds

- **Average Plan Base Price** = SUM(`subscription_plans.price`) / COUNT(`subscription_plans.id`); evaluates to exactly $19.67 across the 3 defined plans.
- **Plan Price Spread** = Aggregated list value across all `subscription_plans` records equals $59.00.
- **Subscription Customer Coverage Ratio** = COUNT(`subscriptions.id`) / COUNT(`web_customers.id`); baseline strictly equals 1.0 (1,200 subscriptions / 1,200 registered web customers).
- **Active Digital Order Rate** = COUNT(`web_orders.id`) / COUNT(`subscriptions.id`); evaluates to 0.00 as pending shipments have not generated fulfilled orders.

## 3. Subscription & Digital Status Encodings

| Stored Value | Meaning | Counts Toward Active Billing |
| --- | --- | --- |
| `ACTIVE` | Subscription active, eligible for scheduled replenishment cycles | Yes |
| `PAUSED` | Temporarily suspended delivery cadence per customer request | No |
| `CANCELLED` | Formally terminated recurring contract | No |
| `PENDING_SETTLEMENT` | Digital commerce web payment authorization pending capture | No |

## 4. Reporting Caveats

- As of 2026-08-01 05:00:00, `web_orders`, `web_order_items`, `web_payments`, `web_refunds`, `subscription_cycles`, and `subscription_shipments` contain 0 records; queries must handle NULL/zero counts.
- `promo_codes` and `promo_code_redemptions` contain 0 rows; no digital promotion discounts apply to active plans.
- Address tables (`web_addresses`) contain 0 rows; shipping addresses have not been populated in production storage.
- All executed transaction aggregates (58 platform transactions) reflect non-e-commerce operational data.