# Store s01 Opening and Closing Checklist Reference

Operational checklist audit covering opening routines, register settlement verification, and sanitation logs for store `s01` as of 2026-08-20 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning setup verification; must log initial grinder calibrations and early temperature readings. |
| Z-Report Settlement | POS close-out report generated at shift end; recorded in `pos_s01_z_reports` and mirrored in `pos_z_reports`. |
| Drawer Reconciliation | Variance check between counted cash (`cash_drawer_counts`) and expected tender in `register_reconciliations`. |
| Sanitation Routine | Health compliance sweep logged in `sanitation_checks` (network total 320 records, 2026-08-01 to 2026-08-20). |

## Bespoke Metrics & Formulas

- **Register Settlement Variance** = `pos_s01_tenders.amount` − `pos_s01_tickets.total` across the 57 settlement batches in `pos_s01_z_reports` (s01 tender gross: $28,220.89 across 2,372 tenders; s01 ticket gross: $26,479.66 across 2,448 tickets).
- **Grinder Calibration Drift** = Dial setting recorded in `grinder_calibrations`; valid operating window is 15.0 to 38.0 across 322 chain-wide calibration events.
- **Drawer Balance Discrepancy** = Ending count minus opening float in `cash_drawer_counts` (360 network sessions, 2026-08-01 to 2026-08-20); net variance aggregates into `int_cash_variances` ($-26.00 across 216 records).
- **Daily Temperature Compliance** = Pass rate of entries in `temperature_readings` (1,281 readings chain-wide); unlogged days trigger operational warnings.

## Status Encodings

| Stored value | Meaning | Counts toward completed routine |
| --- | --- | --- |
| `pos_s01_z_reports` | Validated end-of-day register settlement (57 records through 2026-08-19). | Yes |
| `sanitation_checks` | Store sanitation sweep logged (320 network records, 2026-08-01..2026-08-20). | Yes |
| `pos_sync_errors` | Checklist or POS batch transmission failure (9 records network-wide). | No |
| `quality_holds` | Operational quarantine on equipment or inventory (0 records logged). | No |

## Reporting Caveats

- `pos_s01_z_reports` covers up to 2026-08-19; the 2026-08-20 closing settlement is in-flight at simulation timestamp 15:30:00.
- `store_tasks` and `store_task_completions` currently contain 0 rows; task compliance must be verified via underlying operational logs (`sanitation_checks`, `grinder_calibrations`, `pos_s01_z_reports`).
- `ops_mart_task_compliance` contains 0 rows; queries must read raw operational tables rather than ops marts.
- Store `s01` operates in `America/Los_Angeles`; morning shift templates start at 05:30 and afternoon shifts start at 13:00.