# Store s06 Daily Sales Flash Reference

Operational date 2026-08-01: flash performance across 8 active stores reporting via `daily_sales_summary` and POS register reconciliations.

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Sales net of discounts and tax released from closed register sessions. |
| Sales Flash | Intra-day snapshot derived from `daily_sales_summary` and `view_daily_sales_flash_summary_2026_08_01`. |
| Void Count | Total line or ticket cancellations recorded in `receipt_voids` during the reporting window. |

## Metrics and Formulas

- **Store ZREL Net Sales** = SUM(`daily_sales_summary.net_sales`) where `store_id = 6`; posts exactly $672.99 for Store s06 on 2026-08-01.
- **Store Flash Void Count** = COUNT(`receipt_voids.void_id`) filtering active register sessions; returns 0 for Store s06.
- **Network Flash Total** = SUM(`zrel_net_sales`) across stores 1 through 8; equals $7,238.93 across 8 summary rows.
- **Drawer Discrepancy** = `cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`; threshold is 0.00 across 18 register reconciliations.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Reconciled register revenue line. | Yes |
| `VOID` | Cancelled line or ticket item (`receipt_voids`). | No |
| `UNPAID` | Active session ticket lacking a matching `receipt_payments` record. | No |

## Reporting Caveats

- Store s06 recorded $672.99 of the $7,238.93 total network flash sales; store 1 had the maximum volume at $1,357.58.
- While `receipt_voids` has 16 lifetime records, `void_count` is 0 across all 8 reporting stores for the 2026-08-01 flash window.
- Only 8 of the 20 total `stores` participate in the daily sales flash table (`daily_sales_summary`).
- 18 sessions are recorded in `register_sessions` and `register_reconciliations` as of simulation timestamp 2026-08-01 15:30:00.