# Cash Handling and Void Policy

Standard operating rules for drawer management, cash float verification, and ZVOID processing across all 18 POS terminals and 20 stores.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cash Float | Configured opening currency base verified in the till drawer prior to shift start (earliest template: 05:30). |
| Over/Short | Variance between physical drawer cash count and expected POS drawer balance at close. |
| ZVOID | Pre-tender cancellation of an entire guest order before payment authorization or receipt generation. |
| Blind Count | Closing physical drawer count performed without POS showing expected cash totals to the cashier. |

## 2. Metric Formulas and Thresholds

- **Cash Over/Short** = `cash_drawer_counts.counted_cash` − `cash_drawer_counts.expected_cash`. Absolute variance > $5.00 requires shift supervisor sign-off; variance > $20.00 requires store manager investigation.
- **Float Discrepancy** = `cash_drawer_counts.opening_float` − assigned standard float amount ($150.00). Must equal $0.00 before register unlocks for sale.
- **ZVOID Rate** = COUNT(`receipt_voids.receipt_id`) ÷ (COUNT(`receipts.receipt_id`) + COUNT(`receipt_voids.receipt_id`)). Flag register if shift rate exceeds 0.03 (3.0%).

## 3. Void and Session Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `OPEN` | Active register drawer session in `register_sessions`. | No |
| `CLOSED` | Shift ended; pending reconciliation count in `cash_drawer_counts`. | No |
| `RECONCILED` | Blind count completed and variance posted to `register_reconciliations`. | No |
| `ZVOID` | Transaction cancelled prior to tender; recorded in `receipt_voids`. | No |
| `SETTLED` | Fully tendered transaction with matching payment lines. | Yes |

## 4. Reporting Caveats

- As of 2026-08-01 04:00:00, tables `register_sessions`, `cash_drawer_counts`, `register_reconciliations`, `receipts`, and `receipt_voids` contain 0 rows; baseline aggregations evaluate to NULL.
- ZVOID records do not populate `receipt_payments` or generate negative rows in `receipt_lines`; analyze `receipt_voids` directly for line-item cancellations.
- POS terminal configurations (`pos_terminal_configs`) enforce blind counts; cashiers cannot read `expected_cash` until closing submission is committed.