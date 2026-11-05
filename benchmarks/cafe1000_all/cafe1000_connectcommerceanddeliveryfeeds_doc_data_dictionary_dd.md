# DashDrop Feed Data Dictionary (`dd_`)

## Terminology

| Term | Definition |
| --- | --- |
| Landing Feed | Ingestion schema of 10 tables prefixed with `dd_` capturing raw DashDrop partner data. |
| Payout Batch | Record in `dd_payouts` detailing partner disbursements across linked `dd_payout_lines`. |
| Dispatch Event | Courier lifecycle milestone logged in real time within `dd_delivery_events`. |

## Bespoke Metrics

- **Gross Order Value** = SUM(`dd_order_items.subtotal_cents`) + `dd_orders.tax_cents` + `dd_orders.delivery_fee_cents`.
- **Net Partner Disbursement** = `dd_payouts.gross_amount` − `dd_payouts.commission_amount` + SUM(`dd_adjustments.amount`).
- **Fulfillment Completion Rate** = COUNT(`dd_deliveries.id` WHERE `status = 'DELIVERED'`) ÷ COUNT(`dd_orders.id`); operational SLA target ≥ 0.95.
- **Store Rating Average** = AVG(`dd_ratings.rating_score`); escalates to operations when < 4.20.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `DELIVERED` | Drop-off confirmed by courier. | Yes |
| `CANCELLED` | Order voided prior to restaurant preparation or courier dispatch. | No |
| `REFUNDED` | Post-fulfillment reversal or dispute settlement. | No |
| `DISPATCHED` | Courier picked up order; in transit. | No |

## Reporting Caveats

- As of 2026-08-01 06:00:00, all 10 `dd_*` landing tables (`dd_stores`, `dd_menu_items`, `dd_orders`, `dd_order_items`, `dd_deliveries`, `dd_delivery_events`, `dd_payouts`, `dd_payout_lines`, `dd_adjustments`, `dd_ratings`) hold 0 rows.
- Current active delivery reporting reads from internal core tables: 2 `delivery_partners`, 215 `online_orders` ($1,763.50 gross), 326 `online_order_items`, and 96 `delivery_dispatches`.
- Currency amounts in `dd_orders` and `dd_order_items` are ingested as integer cents; divide by 100 before aggregating with core tables.
- Settlement queries must join `dd_adjustments` to `dd_payouts` on `payout_id` to account for disputed deliveries and store credits.