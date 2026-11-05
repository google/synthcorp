# UrbanEats Feed Data Dictionary (`ue_`)

## Terminology

| Term | Definition |
| --- | --- |
| Landing Zone | 10 raw ingestion tables prefixed `ue_` holding 0 rows at 2026-08-01 06:00:00 baseline. |
| Dispatch | Courier lifecycle tracked via `ue_couriers` and `ue_trip_events`. |
| Settlement | Partner remittance payload across `ue_settlements` and `ue_settlement_lines`. |
| Dispute | Partner reconciliation adjustment or chargeback itemized in `ue_disputes`. |

## Bespoke Metrics

- **Partner Net Remittance** = SUM(`net_amount`) in `ue_settlements` − SUM(`dispute_amount`) from `ue_disputes` WHERE `dispute_status = 'UPHELD'`.
- **Fulfillment Rate** = COUNT(`order_id`) WHERE `order_status = 'DELIVERED'` ÷ COUNT(`order_id`) reading `ue_orders`; target threshold is ≥ 0.98.
- **Line Fill Rate** = SUM(`fulfilled_quantity`) ÷ SUM(`ordered_quantity`) reading `ue_order_lines`.
- **Customer Satisfaction Score** = AVG(`rating_score`) reading `ue_reviews`; threshold target is ≥ 4.50.

## Status Encodings

| Stored value | Meaning | Counts toward net payout |
| --- | --- | --- |
| `DELIVERED` | Handover confirmed in `ue_orders`. | Yes |
| `CANCELLED` | Order cancelled before fulfillment in `ue_orders`. | No |
| `UPHELD` | Customer dispute approved in `ue_disputes`. | Yes (deduction) |
| `REJECTED` | Customer dispute dismissed in `ue_disputes`. | No |

## Reporting Caveats

- All 10 feed tables (`ue_locations`, `ue_catalog_items`, `ue_orders`, `ue_order_lines`, `ue_couriers`, `ue_trip_events`, `ue_settlements`, `ue_settlement_lines`, `ue_disputes`, `ue_reviews`) currently contain 0 rows.
- Current delivery operations reside in internal tables: `delivery_partners` (2 rows), `online_orders` (215 rows, $1,763.50 gross), and `delivery_dispatches` (96 rows).
- Products in `ue_catalog_items` map directly to the 16 active records in `menu_items`; unmapped catalog SKUs reject the ingestion payload.
- Adjustments in `ue_settlement_lines` must reconcile against `online_orders` on partner order reference before posting to financial ledgers.