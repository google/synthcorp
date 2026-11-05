# Store s01 Opening and Closing Operational Reference

Operational checklists, register settlements, and sanitation verification for store s01 spanning 2026-08-01 through 2026-08-03.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | POS terminal operational run from opening count to closing Z-report (`register_sessions`). |
| Z-Report | Final end-of-day register settlement balancing tender totals against tickets (`pos_z_reports`, `pos_s01_z_reports`). |
| Cash Drawer Count | Physical currency tally conducted at session opening and closing (`cash_drawer_counts`). |
| Sanitation Check | Scheduled health, equipment, and cleaning audit logged per store shift (`sanitation_checks`). |

## Metrics & Verification Formulas

- **Drawer Variance** = `actual_amount` - `expected_amount` from `cash_drawer_counts`. Flag for manager review if absolute variance > $0.00.
- **Register Settlement Balance** = SUM(`pos_s01_tenders.amount`) - SUM(`pos_s01_tickets.total_amount`). Store s01 recorded 278 tickets ($2,669.83) against 271 tenders ($2,856.62).
- **Z-Report Reconciliation** = SUM(`amount`) grouped by `z_report_id` in `pos_s01_z_reports` (6 records total across 2026-08-01 to 2026-08-02).
- **Grinder Calibration Threshold** = Espresso dose/extraction timing within range [18.0, 35.0] seconds in `grinder_calibrations`.

## Encodings & Check Classifications

| Stored value | Meaning | Checklist Phase | Counts toward audit |
| --- | --- | --- | --- |
| `OPEN` | Active drawer session initiated during morning open checklist | Opening | No |
| `CLOSED` | Terminal closed, audited, and drawer reconciled | Closing | Yes |
| `PASS` | Sanitation check or temperature reading meets operating threshold | Opening / Closing | Yes |
| `FAIL` | Sub-standard temperature reading or sanitation check failure | Opening / Closing | Yes |

## Reporting Caveats

- `pos_s01_z_reports` covers 6 settled batches across 2026-08-01 and 2026-08-02; 2026-08-03 register reconciliations remain in `register_sessions` prior to midnight batch export.
- Across all network stores, 48 records exist in `sanitation_checks` and 192 in `temperature_readings` between 2026-08-01 and 2026-08-03; missing timestamps indicate unsubmitted task checklists.
- Operational task templates (`store_task_templates`: 12 rows) define daily workflows, but execution logs (`store_tasks`, `store_task_completions`) contain 0 rows; evaluate opening/closing completeness via `pos_s01_z_reports` and `sanitation_checks`.
- Store s01 logged 278 tickets and 634 ticket items; voided items post to `pos_voids_raw` (26 rows network-wide) rather than generating negative line amounts.