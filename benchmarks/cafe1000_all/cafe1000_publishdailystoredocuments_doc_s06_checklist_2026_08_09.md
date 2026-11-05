# Store s06 Opening and Closing Checklist: Operational Reference

Operational checklists, register settlement, and sanitation routines for store `s06` across the operational window 2026-08-01 through 2026-08-09.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Shift Template | Standard scheduled coverage block; earliest start `05:30`, latest close `13:00`. |
| Register Reconciliation | Daily drawer count balancing in `register_reconciliations` (162 chain-wide rows). |
| POS Z-Report | Final end-of-day register settlement export (`pos_s06_z_reports`, 16 records for s06). |
| Sanitation Check | Food safety and sanitation audit recorded in `sanitation_checks` (144 chain-wide rows). |

## 2. Bespoke Metric Formulas & Thresholds

- **s06 Ticket Average**: `pos_s06_tickets` gross amount ($6,022.16) ÷ volume (644 tickets) = $9.35 threshold.
- **s06 Tender Settlement Rate**: `pos_s06_tenders` gross amount ($6,360.94) across 619 records = $10.28 per transaction.
- **Grinder Dial-In Calibration**: Evaluated via `grinder_calibrations`; must read between 17.0 and 38.0.
- **Cash Variance**: Computed in `int_cash_variances` (18 records chain-wide totaling -$1.00); variance threshold is $0.00 in `rpt_cash_variance_daily`.

## 3. Status Code Encodings

| Stored value | Meaning | Operational Checklist Status |
| --- | --- | --- |
| `ACTIVE_L2` | Active store operational level | Operational |
| `ZREL` | Register release / Z-report verified settlement | Counts |
| `0` | Unassigned / missing completion state | Pending |
| `1` | Task completed / shift verified | Verified |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` have 0 rows; task verification relies directly on `sanitation_checks` (144 rows) and `pos_s06_z_reports` (16 rows).
- POS settlement data for store `s06` is partitioned in `pos_s06_tickets` (644 rows, $6,022.16) and `pos_s06_ticket_items` (1,417 rows, $6,212.15); do not query `stg_bb_tickets` (0 rows).
- `temperature_readings` total 576 rows across 2026-08-01 to 2026-08-09; zero rows logged in `temperature_excursions`.
- Water filter routine completions are isolated to 2026-08-07 across 16 total events in `water_filter_changes`.