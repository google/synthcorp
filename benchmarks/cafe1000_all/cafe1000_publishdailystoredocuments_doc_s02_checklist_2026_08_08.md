# Store s02 Opening and Closing Checklist Reference

Operational rules for Store s02 opening routines, register settlements, and sanitation verification based on system state through 2026-08-08 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning verification logged prior to 05:30 open, covering dial-in calibration and baseline refrigeration temperatures. |
| Z-Report | Final daily register settlement reading stored in `pos_s02_z_reports` (21 reports between 2026-08-01 and 2026-08-07). |
| Cash Drawer Count | Mid-day and closing drawer balance logged in `cash_drawer_counts` against `register_sessions`. |
| Sanitation Check | Routine equipment and surface cleanliness verification stored in `sanitation_checks` (128 chain-wide rows). |

## 2. Bespoke Metrics & Thresholds

- **Register Cash Variance** = `counted_amount` − `expected_amount` from `register_reconciliations`; must equal $0.00 for clean closing settlement verification.
- **Grinder Calibration Threshold** = `setting` column in `grinder_calibrations`; must test within 17.0 to 38.0 inclusive during morning dial-in.
- **Refrigeration Temperature Compliance** = `temperature_reading` from `temperature_readings` (512 chain-wide rows); excursions outside standard limits must trigger an alert (0 currently logged in `temperature_excursions`).
- **Settlement Tender Reconciliation** = SUM(`pos_s02_tenders.amount`) matched to `pos_s02_z_reports.total_tender`; s02 recorded 842 tenders totaling $8,206.87 against 877 tickets ($7,751.89 gross).

## 3. Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `CLOSED` | Shift completed, drawer counted, and Z-report generated | Yes |
| `ZREL` | Reconciled register batch released to accounting ledger | Yes |
| `OPEN` | Active shift session prior to final reconciliation drop | No |
| `VOID` | Cancelled receipt transaction recorded in `receipt_voids` | No |

## 4. Reporting Caveats

- Store s02 timestamps adhere strictly to `America/Los_Angeles`; midnight-spanning shifts assign to the date of `shift_templates` start (earliest 05:30).
- `store_tasks` and `store_task_completions` contain 0 records; completion compliance is derived directly from `sanitation_checks`, `temperature_readings`, and `grinder_calibrations`.
- Closing verification for 2026-08-08 is pending; `pos_s02_z_reports` contains data only through 2026-08-07.
- Gross tender sum ($8,206.87 across 842 lines) exceeds ticket gross ($7,751.89 across 877 lines) due to tip pool collections recorded at checkout.