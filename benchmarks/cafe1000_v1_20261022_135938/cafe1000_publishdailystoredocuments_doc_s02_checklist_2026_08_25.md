# Store s02 Opening and Closing Checklist Reference

Operational checklist rules covering opening dial-in tasks, register settlement verification, and sanitation routines for Store s02.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Dial-in | Espresso calibration logged in `grinder_calibrations` (valid range 15.0 to 38.0). |
| Z-Report | Final register settlement summary logged in `pos_s02_z_reports` (72 completed records). |
| Drawer Count | Physical cash audit logged in `cash_drawer_counts` at register close (450 system rows). |
| Sanitation Check | Food safety and hygiene inspection logged in `sanitation_checks` (400 chain rows). |

## 2. Bespoke Metrics & Thresholds

- **Cash Drawer Variance** = SUM(`actual_cash` − `expected_cash`) from `cash_drawer_counts`. Tolerance is $0.00; Store s02 reflects $0.00 in `rpt_cash_variance_daily`.
- **Z-Report Tender Alignment** = `pos_s02_tenders` gross amount ($36,906.78 across 2,965 records) reconciled against 72 `pos_s02_z_reports` between 2026-08-01 and 2026-08-24.
- **Grinder Calibration Boundary** = `setting` column in `grinder_calibrations`; must evaluate between 15.0 (min) and 38.0 (max).
- **Average Ticket Settlement** = `pos_s02_tickets` gross revenue ($34,754.69) ÷ 3,071 completed tickets = $11.32.

## 3. Status and Task Encodings

| Stored value | Meaning | Validates checklist |
| --- | --- | --- |
| `OPEN` | Early opening shift template starting at 05:30 (`shift_templates`). | Yes |
| `CLOSED` | Shift completion template concluding at 13:00 or register close. | Yes |
| `Z_REPORT` | Settled end-of-day register closure (72 runs in `pos_s02_z_reports`). | Yes |
| `RECONCILED` | Balanced drawer count in `register_reconciliations` (450 total rows). | Yes |

## 4. Reporting Caveats

- Store s02 ticket data covers 2026-08-01 to 2026-08-24; operational window operates under timezone `America/Los_Angeles`.
- Chain tables (`sanitation_checks` with 400 rows, `temperature_readings` with 1,601 rows) store all store logs; filter explicitly on `store_id = 's02'`.
- Opening shift template starts at 05:30; drawer activity logged prior to 05:30 represents unauthorized system access or offline cache flush.
- `pos_s02_ticket_items` records 7,900 items totaling $35,880.75; discount lines bridge the gap to ticket gross amount ($34,754.69).