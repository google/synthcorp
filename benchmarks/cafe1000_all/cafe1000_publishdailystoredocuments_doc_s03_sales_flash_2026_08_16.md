# Store s03 Daily Sales Flash & Revenue Reconciliation Reference

Operational reference for store s03 daily revenue flash, void audit, and POS register reconciliations.

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Flash revenue metric calculated from completed sales transactions excluding voids and sales tax. |
| Total Void Count | Count of line- or ticket-level void transactions (`void_count`) recorded in the register session. |
| Daily Sales Flash | Daily preliminary revenue report generated per store prior to GL posting and reconciliation. |
| Register Reconciliation | End-of-day register balancing matching drawer counts against POS z-reports. |

## Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`net_amount`) filtered by completed transaction status codes in daily flash summary views. Store 3 (s03) daily flash figure is 913.71.
- **Void Count** = COUNT(`void_id`) from `receipt_voids` or raw POS void lines; evaluates to 0 across all 8 active stores in the daily flash summary.
- **Network Flash Sales Total** = SUM(`zrel_net_sales`) across store IDs 1 through 8 = 8,811.87 (Store 1: 1342.35, Store 2: 1256.91, Store 3: 913.71, Store 4: 1046.34, Store 5: 1073.57, Store 6: 997.60, Store 7: 1119.40, Store 8: 1061.94).

## Status Code Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released revenue transaction eligible for flash reporting | Yes |
| `VOID` | Cancelled line or ticket; tracked under `void_count` | No |
| `REFUND` | Customer return transaction (`refunds` count = 32) | No |

## Reporting Caveats

- Store s03 operational tables contain 1,206 tickets, 2,940 ticket items, and 1,160 tenders across 30 POS Z-reports.
- Cash drawer counts and register reconciliations total 288 records across active simulation dates (2026-08-01 through 2026-08-16).
- POS sync errors logged 7 rows; records with unverified sync state must not be merged into the unified flash view.
- Offline and delivery app adjustments (`dd_adjustments` = 54 rows, `ue_disputes` = 52 rows) reconcile independently of in-store daily flash registers.