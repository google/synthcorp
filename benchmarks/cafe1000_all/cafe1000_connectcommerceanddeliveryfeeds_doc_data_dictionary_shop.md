# ShopCart Landing Zone Data Dictionary (shop_)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Landing Zone | Staging surface containing 18 raw tables prefixed with `shop_` for the ShopCart platform. |
| Order Record | Digital purchase entity stored in `shop_orders` with corresponding line items in `shop_order_line_items`. |
| Webhook Event | Ingested webhook delivery payload logged in `shop_webhook_events`. |
| Abandoned Checkout | Cart session initiated but not converted, captured in `shop_abandoned_checkouts`. |

## 2. Bespoke Metrics

- **Gross Landing Sales** = SUM(`total_price`) from `shop_orders`.
- **Net Settled Amount** = SUM(`amount`) WHERE `kind = 'sale'` minus SUM(`amount`) WHERE `kind = 'refund'` in `shop_transactions`.
- **Order Refund Rate** = COUNT(DISTINCT `order_id`) from `shop_refunds` ÷ NULLIF(COUNT(DISTINCT `id`), 0) from `shop_orders`.
- **Checkout Recovery Rate** = COUNT(`completed_at`) ÷ NULLIF(COUNT(`id`), 0) from `shop_abandoned_checkouts`.

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `paid` | Transaction captured and settled | Yes |
| `pending` | Authorization placed; capture pending | No |
| `refunded` | Amount reversed via `shop_refunds` | No |
| `voided` | Authorization cancelled prior to settlement | No |

## 4. Reporting Caveats

- As of simulation timestamp 2026-08-01 06:00:00, all 18 `shop_` landing tables contain exactly 0 rows; pipelines in `data_pipelines` have not yet staged batch data.
- Legacy web accounts in `web_customers` (1,200 rows) are decoupled and not backfilled into `shop_customers`.
- Foreign currency transactions in `shop_orders` require multiplication by `rate` from `fx_rates` before aggregation.
- Ingestion in `shop_webhook_events` allows duplicate deliveries; queries must deduplicate by event ID prior to joining `shop_orders`.