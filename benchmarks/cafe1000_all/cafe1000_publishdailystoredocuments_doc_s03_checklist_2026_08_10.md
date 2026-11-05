# Store s03 Opening and Closing Checklist Reference

Operational checklist audit covering opening prep, register settlements, and sanitation logs for store s03 through 2026-08-10 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Mandatory pre-opening operational tasks scheduled from 05:30 shift template start. |
| Z-Report | Final register settlement report balancing POS drawers; store s03 logged 18 reports. |
| Sanitation Check | Food safety and surface cleaning logs stored in `sanitation_checks` (160 total network records). |
| Dial-In Setting | Burr calibration recorded in `grinder_calibrations`, constrained to steps 16.0 through 38.0. |

## 2. Bespoke Metrics & Thresholds

- **Cash Variance** = SUM(`counted_amount` - `expected_amount`) from `register_reconciliations` and `cash_drawer_counts`; network tolerance threshold is $0.00 (`int_cash_variances` tracks -$3.00 total across 36 rows).
- **Settlement Tender Capture** = SUM(`amount`) in `pos_s03_tenders`; store s03 ground truth target is $7,524.91 across 692 transactions.
- **Grinder Calibration Threshold** = Dial step in `grinder_calibrations`; must remain between 16.0 and 38.0 before opening.
- **Ticket Item Settlement Ratio** = SUM(`price` * `quantity`) in `pos_s03_ticket_items` ($7,316.25, 1,686 items) against `pos_s03_tickets` ($7,090.34, 723 tickets).

## 3. Status Encodings

| Stored value | Meaning | Counts toward completion |
| --- | --- | --- |
| `ZREL` | Register release and reconciliation batch settled | Yes |
| `ACTIVE_L2` | Dual-signoff verified for drawer counts and sanitation | Yes |
| `OPEN` | Shift or drawer active; settlement pending | No |
| `VOID` | Voided transaction or cancelled check (`pos_voids_raw`) | No |

## 4. Reporting Caveats

- `pos_s03_z_reports` contains 18 records spanning 2026-08-01 through 2026-08-09; closing settlement for 2026-08-10 is unclosed at simulation time 15:30:00.
- `store_tasks` and `store_task_completions` have 0 rows; task compliance must be derived via `sanitation_checks` and `register_reconciliations`.
- Shift templates span 05:30 to 13:00; checks logged outside scheduled shift assignments must be audited against `time_punches`.
- POS tender volume ($7,524.91 across 692 tenders) exceeds ticket gross revenue ($7,090.34) due to non-ticket payment processing and tip settlement lines.