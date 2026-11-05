# Delivery Partner Playbook — Cafe 1000

## 1. Terminology

| Term | Definition |
| --- | --- |
| Delivery Net Revenue | Total realized revenue from 3P channels, defined as net partner payout rather than gross cart checkout. |
| DashDrop Commission | Contracted 22% platform fee withheld prior to settlement distribution. |
| UrbanEats Commission | Contracted 25% platform fee withheld prior to settlement distribution. |
| Dispute Adjustment | Ad-hoc refunds, missing item credits, or chargebacks recorded solely inside delivery partner payout feeds. |

## 2. Metric Formulas

- **Delivery Net Revenue** = `SUM(dd_payouts.net_payout) + SUM(ue_settlements.payout_amount)`. Never use `SUM(online_orders.total_amount)`.
- **DashDrop Expected Payout** = `online_orders.total_amount * 0.78` + `dd_payouts.dispute_amount` (reads gross from `online_orders`, net adjustments from `dd_payouts`).
- **UrbanEats Expected Payout** = `online_orders.total_amount * 0.75` + `ue_settlements.dispute_amount` (reads gross from `online_orders`, net adjustments from `ue_settlements`).

## 3. Partner Encodings

| Stored value | Meaning | Commission Rate | Primary Table | Counts toward Net Revenue |
| --- | --- | --- | --- | --- |
| `DashDrop` | Delivery aggregator partner | 22% | `dd_payouts` | Yes |
| `UrbanEats` | Delivery aggregator partner | 25% | `ue_settlements` | Yes |

## 4. Reporting Caveats

- `online_orders.total_amount` represents gross customer cart subtotal; querying it directly overstates delivery revenue by 22% or 25% plus customer disputes.
- Dispute adjustments and order-level chargebacks are missing from POS and `online_orders` tables; they populate strictly within the external partner feeds (`dd_payouts`, `ue_settlements`).
- The database contains 2 active delivery entities in `delivery_partners`.
- Partner feed timestamps represent settlement deposit dates, not POS order placement dates.