# Warehouse Catalog: Fact (`fct_`) & Pre-Aggregate (`agg_`) Architecture

Standup catalog as of 2026-08-08 10:00:00 covering 24 `fct_` fact tables and 10 `agg_` pre-aggregate tables across 876 executed warehouse transactions.

## Terminology

| Term | Definition |
| --- | --- |
| `fct_` Table | Atomic grain transactional event layer; 24 defined catalog tables currently standing at 0 loaded rows pending pipeline execution. |
| `agg_` Table | Dimensional roll-up mart layer; 10 pre-aggregated summary tables across store, hour, day, region, brand, and customer grains (0 loaded rows). |
| Operational Source | Source entities feeding facts, including 6,123 `receipts`, 1,723 `online_orders`, and 74 `wholesale_orders`. |
| Settlement Window | Card reconciliation batch cycle covering 56 `cardproc_batches` totaling $47,885.21 and 56 `card_settlements` totaling $1,092.48. |

## Bespoke Metric Formulas and Thresholds

- **POS Ticket Net Amount** = SUM(`gross_amount` - `discount_amount`) from `receipts`; baseline volume is 6,123 receipts averaging $9.48 ($58,062.50 total).
- **Wholesale Order Value** = SUM(`order_total`) from `wholesale_orders`; exactly 74 records evaluated at $300.00 average ticket ($22,200.00 total).
- **Gift Card Activation Parity** = SUM(`amount`) from `giftproc_activations`; target aligns 534 activations at $37.87 average ($20,225.00 total).
- **Franchise Daily Sales Baseline** = SUM(`net_sales`) from `franchise_daily_sales_reports`; threshold spans 84 store-day reports totaling $4,828.00 ($57.48 average).

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `completed` | Transaction settled and finalized across POS or channel order | Yes |
| `refunded` | Reversed ticket or order; captures 8 `refunds` ($24.00 total) | No |
| `voided` | Cancelled line or ticket; traces 122 raw `receipt_voids` | No |
| `ZREL` | Zero-price release / promotional redemption ledger status | Yes |

## Reporting Caveats

- All 24 `fct_` fact tables and 10 `agg_` pre-aggregate summary tables currently register 0 rows; queries must target operational and staging tables until the ETL pipeline run executes.
- Operational receipts range strictly from 2026-08-01 through 2026-08-08; date dimension joins against `dim_date` (123 rows) outside this window return null facts.
- Wholesale order lines (113 rows, $6,780.00) differ from wholesale invoice lines (125 rows, $7,500.00); match on invoice lines for billed financial reporting.
- Delivery aggregations must reconcile separately between DoorDash (451 `dd_orders`) and UberEats (418 `ue_orders`).