# Store s02 Opening and Closing Checklist Reference

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Terminal register settlement record in `pos_s02_z_reports` (78 records, 2026-08-01 to 2026-08-26). |
| Drawer Reconciliation | System vs. physical drawer balancing recorded in `cash_drawer_counts` and `register_reconciliations` (486 network rows). |
| Grinder Calibration | Opening task equipment dial-in logged in `grinder_calibrations` (operational range: 15.0 to 38.0). |
| Sanitation Check | Health and clean-down logs logged in `sanitation_checks` (432 network rows, 2026-08-01 to 2026-08-27). |

## Metric Formulas and Thresholds

- **Register Cash Variance** = `counted_cash` - `expected_cash` from `register_reconciliations`; network variance across 342 rows in `int_cash_variances` totals $-37.00.
- **Settlement Verification Ratio** = SUM(`amount`) in `pos_s02_tenders` ($40,619.82 across 3,209 rows) ÷ SUM(`total_amount`) in `pos_s02_tickets` ($38,227.84 across 3,320 rows).
- **Dial-In Calibration Threshold** = `calibration_metric` from `grinder_calibrations`; must verify within [15.0, 38.0] during morning setup.
- **Sanitation Routine Frequency** = COUNT(`sanitation_checks`) entries per operational day; tracked network-wide from 2026-08-01 to 2026-08-27.

## Checklist Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `05:30` | Opening shift start time in `shift_templates` | Yes |
| `13:00` | Closing/midday template handover in `shift_templates` | Yes |
| `America/Los_Angeles` | Store operational timezone in `stores` | Yes |

## Reporting Caveats

- `store_task_templates` contains 12 templates, but `store_tasks` and `store_task_completions` contain 0 rows; checklist audit queries must join directly to `pos_s02_z_reports`, `grinder_calibrations`, and `sanitation_checks`.
- Store s02 settlement history in `pos_s02_z_reports` ends on 2026-08-26; as of simulation timestamp 2026-08-27 15:30:00, the current day closing checklist is unclosed.
- Routine water filtration maintenance in `water_filter_changes` (48 rows) occurs bi-weekly (2026-08-07 to 2026-08-21), not on daily sanitation checklists.
- Net ticket revenue in `pos_s02_tickets` ($38,227.84 across 3,320 tickets) differs from `pos_s02_ticket_items` ($39,453.10 across 8,672 items) due to item-level promotional adjustments.