# Store s05 Opening and Closing Checklist Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Mandatory pre-trade verification completed prior to 05:30 shift template start, covering grinder calibration and refrigeration temperatures. |
| Z-Report | Final end-of-day register closure report generated in POS (`pos_s05_z_reports`); seals the session. |
| Drawer Reconciliation | Variance calculation matching physical count in `cash_drawer_counts` against system expected amount in `register_reconciliations`. |
| Sanitation Check | Daily sanitation and hygiene execution logged in `sanitation_checks` (208 chain-wide logs, 2026-08-01 to 2026-08-13). |

## 2. Bespoke Metrics & Thresholds

- **Grinder Calibration Threshold** = `grinder_calibrations.setting` must register between 16.0 and 38.0 during dial-in opening routines (210 network calibrations recorded).
- **Cash Variance** = `cash_drawer_counts.counted_cash` − `cash_drawer_counts.expected_cash`. Network variance across 90 `int_cash_variances` records sums to -$11.00 (average -$0.12).
- **Register Settlement Verification** = Count of `pos_s05_z_reports` (24 rows) must reconcile 1:1 against completed `register_sessions` for Store s05 between 2026-08-01 and 2026-08-12.
- **Sanitation Audit Pass** = `sanitation_checks` records verified against paired cold-storage units in `temperature_readings` (832 total logs).

## 3. Checklist Encodings

| Stored Value | Operational Meaning | Counts Toward Daily Close |
| --- | --- | --- |
| `05:30` | Opening shift start in `shift_templates`; initiates dial-in and temperature logs. | Yes |
| `13:00` | Mid-day shift handoff template; triggers register drawer audit. | Yes |
| `Z_REPORT` | End-of-day register reconciliation logged in `pos_s05_z_reports` (24 settled batches). | Yes |
| `PENDING` | Shift open without matching `register_reconciliations` row; 0 instances permitted at close. | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist tracking queries must join `register_reconciliations`, `pos_s05_z_reports`, and `sanitation_checks`.
- Store s05 POS operational history covers 2026-08-01 through 2026-08-12; checklist records for simulation date 2026-08-13 15:30:00 remain unclosed.
- `pos_s05_tickets` records 1,000 tickets ($10,243.56) against 967 tenders in `pos_s05_tenders` ($10,850.41); gross tender exceeds tickets due to over-tendering and tip lines.
- Filter exchange checklists occurred once on 2026-08-07 across 16 units (`water_filter_changes`); water verification tasks prior to 2026-08-07 reflect previous cycle.