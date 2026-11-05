# Store s01 Opening and Closing Checklist Reference

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | POS end-of-day register settlement summary stored in `pos_s01_z_reports` (27 rows). |
| Cash Reconciliation | Comparison of physical drawer cash count against expected register balance in `register_reconciliations` (180 enterprise rows). |
| Sanitation Check | Daily facility sanitation and hygiene routine tracked in `sanitation_checks` (160 enterprise rows). |
| Dial-In Calibration | Morning grinder burr adjustment setting logged in `grinder_calibrations` (162 rows). |

## Operational Formulas & Thresholds

- **Cash Variance** = `counted_cash` − `expected_cash` from `register_reconciliations`; aggregated in `int_cash_variances` (net -$3.00 over 36 records, average -$0.08).
- **POS Ticket Average** = SUM(`pos_s01_tickets.amount`) ÷ COUNT(`pos_s01_tickets`); historical benchmark is $9.86 ($11,752.59 gross across 1,192 tickets).
- **Grinder Calibration Threshold** = `grind_setting` in `grinder_calibrations`; acceptable operational range spans 16.0 to 38.0.
- **Tender Settlement Intake** = SUM(`pos_s01_tenders.amount`); totals $12,541.79 across 1,155 processed tender records (average $10.86 per tender).

## Reporting Caveats

- Workflow execution tables `store_tasks` and `store_task_completions` contain 0 rows; opening/closing checklist auditing requires proxy queries against `sanitation_checks`, `register_reconciliations`, and `pos_s01_z_reports`.
- Store s01 operates under timezone `America/Los_Angeles`; morning opening shifts follow `shift_templates` starting at 05:30.
- `pos_s01_z_reports` records 27 reconciliation batches between 2026-08-01 and 2026-08-09, averaging exactly 3 register closes per calendar day.
- Periodic preventive maintenance for water filtration is logged separately in `water_filter_changes` (16 enterprise rows, active on 2026-08-07).