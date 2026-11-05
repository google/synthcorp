# Store s03 Daily Sales Flash Reference

## Business Terminology

| Term | Definition |
| --- | --- |
| ZREL | Z-Report Release; finalized daily store register close sales figure extracted for flash reporting. |
| Sales Flash | Daily snapshot of net sales and register events prior to full accounting ledger posting. |
| Register Reconciliation | End-of-day verification aligning drawer counts to tender totals across register sessions. |
| POS Void | Line or ticket cancellation logged during active register sessions prior to settlement. |

## Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`pos_s03_tenders.amount`) minus line discounts in `pos_discounts_raw`; evaluates to $663.27 for Store s03 (`store_id = 3`) flash reporting.
- **Total Void Count** = COUNT(`pos_voids_raw.id`) filtered by store register session; evaluates to 0 for Store s03 daily flash.
- **Cash Drawer Reconciliation Variance** = SUM(`cash_drawer_counts.actual_amount`) − SUM(`pos_s03_tenders.amount`) across closed sessions in `register_reconciliations`.

## Status and Category Encodings

| Stored Value | Meaning | Counts Toward Net Sales |
| --- | --- | --- |
| `ZREL` | Reconciled Z-report daily sales flash release | Yes |
| `CLOSED` | Register session closed and reconciled | Yes |
| `VOID` | Cancelled item transaction in `pos_voids_raw` | No |
| `REFUND` | Settled return reversal in `refunds` | No |

## Reporting Caveats

- Store 3 flash records $663.27 ZREL net sales and 0 voids; cumulative store activity tracks 406 tickets ($3,785.44), 911 ticket items ($3,900.00), and 387 tenders ($4,011.68) across 10 Z-reports.
- Network flash across stores 1 through 8 totals $6,679.72 ZREL net sales with 0 total voids.
- Operating timestamps adhere strictly to `America/Los_Angeles` timezone with POS operational logs spanning 2026-08-01 through 2026-08-05.
- Exclude unresolved batch records flagged in `pos_sync_errors` (2 rows) from flash aggregations.