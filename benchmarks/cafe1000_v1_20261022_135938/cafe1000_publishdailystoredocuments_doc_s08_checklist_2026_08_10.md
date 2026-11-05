# Store s08 Operational Checklist: Opening, Settlement & Sanitation

Store s08 reference covering opening procedures, POS register settlement verification, and food safety sanitation routines as of simulation timestamp 2026-08-10 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register closing report generated in `pos_s08_z_reports` / `pos_z_reports` (18 store runs, 155 chain-wide). |
| Grinder Calibration | Espresso dial-in grind size and flow audit recorded in `grinder_calibrations`; store range spans 16.0 to 38.0. |
| Sanitation Check | Daily routine logging surface hygiene and critical control points in `sanitation_checks` (160 enterprise records). |
| Register Reconciliation | Matching cash drawer counts against system tender tallies via `register_reconciliations` (180 total records). |

## 2. Bespoke Metrics & Thresholds

- **Store s08 Ticket Settlement Amount**: SUM(`pos_s08_tenders.amount`) = $8,203.15 across 776 tenders, balancing 802 tickets totaling $7,685.78 gross ticket value.
- **Grinder Calibration Dial-in Window**: `grinder_calibrations.setting` must remain within operational bounds [16.0, 38.0] during morning opening checklist routines.
- **Drawer Reconciliation Variance**: `cash_drawer_counts.actual_amount` − `register_sessions.expected_amount`; chain network total cash variance tracked at $-3.00 across 36 rows in `int_cash_variances`.
- **Equipment Water Filter Renewal**: Periodic maintenance check against `water_filter_changes` (16 enterprise rows completed 2026-08-07).

## 3. Status Encodings & Operational States

| Stored value | Meaning | Included in Settlement / Audit |
| --- | --- | --- |
| `pos_s08_z_reports` | Verified end-of-day closing settlement (18 records, 2026-08-01 to 2026-08-09). | Yes |
| `temperature_readings` | Refrigerator/equipment food safety checks (640 chain records). | Yes |
| `sanitation_checks` | Sanitation checklist tasks completed (160 rows, 2026-08-01 to 2026-08-10). | Yes |
| `health_inspections` | Formal health inspection logged (1 row, 2026-08-10 10:00:00). | Yes |

## 4. Reporting Caveats

- Checklist tasks in `store_tasks` and `store_task_completions` contain 0 rows; opening/closing routines must be validated directly using `pos_s08_z_reports`, `register_reconciliations`, and `sanitation_checks`.
- POS sync failures are present: 3 rows in `pos_sync_errors` require verification before finalizing daily reconciliations.
- Store s08 ticket-item gross revenue reflects $7,931.35 across 1,820 line items, which differs from raw ticket tender totals ($8,203.15) due to tips and tax adjustments.