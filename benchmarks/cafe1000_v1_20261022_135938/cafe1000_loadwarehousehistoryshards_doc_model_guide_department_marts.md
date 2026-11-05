# Warehouse Model Guide: Department Data Marts (`fin_mart_`, `ops_mart_`, `mkt_mart_`)

## Business Terminology

| Term | Definition |
| --- | --- |
| `fin_mart_` | Finance mart layer reporting net revenue, P&L, general ledger rollups, and cash positions across company stores and franchise networks. |
| `ops_mart_` | Operations mart layer tracking store task compliance, equipment telemetry, refrigeration safety, and 3rd-party delivery dispatch adherence. |
| `mkt_mart_` | Marketing mart layer calculating multi-channel attribution, promotion lift, loyalty cohort conversion, and customer segmentation. |
| `ZREL` | Zero-revenue or zero-point release state tracked in loyalty member reporting views (`view_member_zrel_count_2026_08_08`). |

## Bespoke Metric Formulas

- **Net Sales ($)** = SUM(`receipt_lines.line_total`) − SUM(`refunds.refund_amount`), excluding records present in `receipt_voids` (122 void records; 16 refunds totaling $72.00).
- **Delivery Platform SLA Rate** = COUNT(`delivery_dispatches.dispatch_id`) completed on time ÷ (COUNT(`dd_orders.order_id`) [451 rows] + COUNT(`ue_orders.order_id`) [418 rows]).
- **Refrigeration Violation Rate** = COUNT(`iot_alerts.alert_id`) [16 rows] ÷ COUNT(`temperature_readings.reading_id`) [512 rows], threshold breach flagged when > 0.02.
- **Loyalty Campaign Lift** = COUNT(`promotion_redemptions.redemption_id`) [1,765 rows] ÷ COUNT(`campaign_sends.send_id`) [1,600 rows] across active marketing campaigns.

## Status Encodings

| Stored value | Meaning | Counts toward mart reporting |
| --- | --- | --- |
| `COMPLETED` | Finalized order in `receipts` (6,123 rows, $58,062.50 gross) or online orders (1,723 rows). | Yes |
| `VOID` | Cancelled register transaction in `receipt_voids` (122 rows); reversed prior to settlement. | No |
| `REFUND` | Returned merchandise line in `refunds` (16 rows, $72.00 gross); offsets net sales. | Deducted |
| `ZREL` | Dormant or zero-spend loyalty account flag in `dim_status_code` / member validation views. | No |

## Reporting Caveats

- Mart summary tables (`fin_mart_*`, `ops_mart_*`, `mkt_mart_*`) contain 0 rows in the live physical layer; queries must run against staged views (`view_daily_sales_flash_summary_*`) and base fact tables.
- POS data covers 8 company stores (`pos_s01` through `pos_s08`), while franchise sales report through 12 separate feeds (`fr_f01` through `fr_f12`, 84 records totaling $4,828.00).
- Partner delivery settlements must reconcile against DoorDash and Uber Eats logs (`ext_dd_reconciliation_20260805` and `ext_ue_reconciliation_20260805`, 20 rows each).
- Historical partitions `fct_receipts_2026_05`, `fct_receipts_2026_06`, and `fct_receipts_2026_07` contain exactly 6,123 snapshot rows each and must not be double-counted with active August receipts.