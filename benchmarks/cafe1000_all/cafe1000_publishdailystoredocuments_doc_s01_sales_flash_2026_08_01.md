# Store s01 Daily Sales Flash & Revenue Reconciliation

## 1. Terminology

| Term | Definition |
| --- | --- |
| Daily Sales Flash | Same-day preliminary sales summary rolled up from POS registers. |
| ZREL Net Sales | Net revenue recognized from closed register transactions. |
| Void Count | Quantity of cancelled receipts captured in daily sales summary records. |
| Register Reconciliation | Shift-end reconciliation balancing drawer cash against session totals. |

## 2. Bespoke Metric Formulas

- **Store Flash Net Sales** = SUM(`zrel_net_sales`) grouped by `store_id`; Store 1 reported 1357.58 on 2026-08-01.
- **Combined Flash Net Revenue** = SUM(`zrel_net_sales`) across stores 1–8 totaling 7238.93 against 793 total `receipts`.
- **Flash Void Count** = SUM(`void_count`) by `store_id`; evaluates to 0 across all 8 reporting stores.

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Final net revenue released from closed POS receipts. | Yes |
| `VOID` | Cancelled transaction recorded in `receipt_voids` (16 rows). | No |

## 4. Reporting Caveats

- Flash feeds show a `void_count` of 0 across stores 1–8, while the operational database records 16 rows in `receipt_voids`.
- Aggregate flash net sales (7238.93) do not include non-flash receipts, where gross revenue totals $7,389.32 across 793 rows.
- The flash report tracks 8 stores, whereas the system maintains 20 stores, 18 `registers`, and 18 `register_reconciliations`.
- Operational cut-off is 2026-08-01 15:30:00 America/Los_Angeles; unclosed register sessions are excluded.