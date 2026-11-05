# Store s04 Opening and Closing Checklist Reference

Operational checklist rules, register settlements, and sanitation logging for Store `s04` across 2026-08-01 through 2026-08-17.

## Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Initial station verification, espresso dial-in calibration, and opening drawer float setup. |
| Z-Report | Final end-of-day register closure record in `pos_z_reports` / `pos_s04_z_reports`. |
| Register Session | Active POS session tied to `register_sessions`, balanced against `cash_drawer_counts`. |
| Sanitation Check | Routine operational audit logged in `sanitation_checks` and summarized in daily food safety logs. |

## Bespoke Metrics & Formulas

- **Register Settlement Variance** = `actual_cash` − `expected_cash` from `register_reconciliations` (or `bb_tbl_drawer_count`). System aggregate variance across 162 records totals `-$15.00`.
- **Store s04 Ticket Average** = SUM(`pos_s04_tickets.amount`) ÷ COUNT(`pos_s04_tickets`), yielding exactly $10.68 across 1,356 tickets ($14,487.31 total).
- **Tender Balancing Ratio** = SUM(`pos_s04_tenders.amount`) ÷ SUM(`pos_s04_tickets.amount`); for `s04`, 1,292 tenders yield $15,317.81 ($11.86 average tender).
- **Grinder Calibration Window** = `grind_setting` from `grinder_calibrations`; must sit within range `15.0` to `38.0`.

## Status Codes & Verification Encodings

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `pos_z_reports` (32 rows for s04) | End-of-day Z-Report executed and closed. | Yes |
| `register_reconciliations` (306 rows) | POS drawer reconciled against physical cash drawer count. | Yes |
| `sanitation_checks` (272 rows) | Shift sanitation and cleaning routine verified completed. | No (Ops Compliance) |
| `receipt_voids` (255 rows) | Voided register transactions; excluded from net settlements. | No |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist execution must be audited via `pos_s04_z_reports` (32 rows), `sanitation_checks`, and `grinder_calibrations`.
- Store `s04` raw POS export spans 2026-08-01 to 2026-08-16 with 32 Z-reports; August 17 transactions remain open in active `register_sessions` as of simulation timestamp `2026-08-17 15:30:00`.
- Drawer counts in `cash_drawer_counts` match 1:1 with `register_sessions` (306 rows chain-wide), but do not include mobile-only dispatches.
- Food safety log summaries for select dates (e.g., 2026-08-07, 2026-08-13, 2026-08-15) report 0 records in views despite daily store operations.