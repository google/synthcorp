# Store s02 Opening and Closing Operational Checklist

Operational checklist tracking covering store s02 opening routines, register settlement verification, and sanitation logs for the active window 2026-08-01 through 2026-08-19 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register settlement logged in `pos_s02_z_reports` (54 records, 2026-08-01 to 2026-08-18). |
| Drawer Reconciliation | Settlement match between physical cash in `cash_drawer_counts` and system totals in `register_reconciliations` (342 sessions). |
| Sanitation Check | Daily facility and equipment sanitation pass recorded in `sanitation_checks` (304 logs network-wide). |
| Grinder Calibration | Morning bar dial-in recorded in `grinder_calibrations` (306 logs across fleet). |

## 2. Bespoke Metrics

- **Register Cash Variance** = `cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`. The int-layer benchmark across 198 rows in `int_cash_variances` is -$23.00 total (average -$0.12 per occurrence).
- **Store s02 Average Ticket** = SUM(`pos_s02_tickets.amount`) ÷ COUNT(`pos_s02_tickets.ticket_id`). Baseline equals $10.65 across 2,273 tickets ($24,196.88 gross amount).
- **Store s02 Tender Average** = SUM(`pos_s02_tenders.amount`) ÷ COUNT(`pos_s02_tenders.tender_id`). Baseline equals $11.73 across 2,189 tenders ($25,667.37 gross amount).
- **Espresso Dial-In Range** = Barista calibration setting logged in `grinder_calibrations`; valid boundary spans 15.0 to 38.0.

## 3. Verification Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `ZREL` | Reconciled register batch verified and released to accounting | Yes |
| `OPEN` | Active register session or shift; closing routines incomplete | No |
| `CLOSED` | Completed shift, verified drawer count, and finished checklists | Yes |
| `EXCURSION` | Equipment temperature or checklist metric outside acceptable par | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task verification must be derived directly from `sanitation_checks` and `pos_s02_z_reports`.
- Store s02 operates in `America/Los_Angeles`; operational shifts run against `shift_templates` spanning 05:30 earliest start to 13:00 latest template start.
- POS Z-reports for s02 close on 2026-08-18; 2026-08-19 reconciliation remains unfinalized at simulation time 15:30:00.
- Cold-chain compliance audits must query `temperature_readings` (1,217 records) as `temperature_excursions` contains 0 rows.