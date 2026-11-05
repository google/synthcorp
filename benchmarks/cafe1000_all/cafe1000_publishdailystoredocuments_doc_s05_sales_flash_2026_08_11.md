# Store s05 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue recognized on finalized register tickets excluding taxes and post-tender refunds. |
| Sales Flash | Provisional store-day report generated prior to finalized register reconciliation. |
| Void Count | Sum of aborted line items or canceled tickets logged during terminal operation. |
| Register Reconciliation | Day-end register closing record logged in `register_reconciliations` (198 total rows). |

## 2. Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`pos_ticket_items_raw.amount`) − SUM(`pos_discounts_raw.discount_amount`) filtered for non-voided tickets; evaluated to $1,065.28 for Store s05 (`store_id` = 5).
- **Store Flash Void Count** = COUNT(`receipt_voids.void_id`) associated with the store session; evaluated to 0 for Store s05.
- **Flash Reconciliation Threshold** = ABS(ZREL Net Sales − `pos_z_reports.gross_amount`); triggers an operational review if variance > $0.00.

## 3. Status Code Encodings

| Stored Value | Meaning | Counts Toward Sales Flash |
| --- | --- | --- |
| `ZREL` | Realized net sales release line | Yes |
| `VOID` | Aborted ticket or voided item in `receipt_voids` | No |
| `REFUND` | Customer refund record in `refunds` | No |

## 4. Reporting Caveats

- Store s05 daily sales flash reports $1,065.28 net sales and 0 voids; full ten-day cumulative performance across 2026-08-01 to 2026-08-10 is 838 tickets ($8,305.07 gross) and 20 `pos_s05_z_reports`.
- Across all 8 monitored stores (s01–s08), each store registers a flash `void_count` of 0, despite 166 table-level rows in `receipt_voids` and 146 in `pos_voids_raw`.
- Store s05 pos tenders total 808 rows ($8,752.75) against 838 tickets; unclosed or multi-tendered sessions must be checked against `register_sessions`.
- Flash reports do not include external platform adjustments from DoorDash (`dd_adjustments`) or UberEats (`ue_disputes`).