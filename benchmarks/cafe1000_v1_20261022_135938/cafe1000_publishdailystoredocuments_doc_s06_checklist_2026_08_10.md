# Store s06 Opening and Closing Checklist Reference

Operational checklist controls for Store s06 covering opening routines, register reconciliation, and sanitation logs across 18 register sessions (2026-08-01 through 2026-08-09).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Verification performed before shift start (05:30 shift template) covering drawer counts and temperature logs. |
| Z-Report | Final end-of-day register closure record in `pos_s06_z_reports` balancing tenders against sales. |
| Cash Variance | Difference between counted physical currency in `cash_drawer_counts` and expected register totals. |
| Sanitation Check | Food safety and sanitation audit recorded under `sanitation_checks` during open/close intervals. |

## 2. Metric Formulas and Thresholds

- **Register Settlement Variance** = `cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`. Investigated if variance ≠ $0.00 (network int cash variance average is -$0.08 across 36 records).
- **Z-Report Sales Reconciliation** = SUM(`pos_s06_tenders.amount`) − SUM(`pos_s06_tickets.total_amount`). Store s06 balances 702 tenders ($7,438.85) against 728 tickets ($7,022.96).
- **Sanitation Cadence Threshold** = Completed twice daily per open store; network benchmark requires 160 checks across 10 operational days (2026-08-01 to 2026-08-10).

## 3. Register and Session Status Encodings

| Stored value | Meaning | Included in Settlement |
| --- | --- | --- |
| `OPEN` | Active register session initiated during morning open (05:30 template). | No |
| `RECONCILED` | Balanced drawer count matching `register_reconciliations`. | Yes |
| `Z_CLOSED` | Terminal settled; generated 18 `pos_s06_z_reports` rows. | Yes |
| `VARIANCE_FLAG` | Drawer variance recorded in `int_cash_variances`. | Yes |

## 4. Reporting Caveats

- Direct checklist tracking tables `store_tasks` and `store_task_completions` contain 0 rows; opening/closing verification queries must join `pos_s06_z_reports` (18 rows) and `sanitation_checks` (160 rows).
- Shift assignment coverage begins at 05:30 for opening procedures and cuts off after evening register pulls via 9 `shift_templates`.
- Register data for s06 terminates at 2026-08-09; transactions on 2026-08-10 remain unbatched in stage buffers.
- Offline discount adjustments raw total ($2,007.17 network across 3509 rows) must be evaluated prior to reconciling gross drawer lines.