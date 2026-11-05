# Store s08 Opening and Closing Operational Reference

Operational logging reference for store s08 across opening routines, register drawer settlement, and sanitation checks through 2026-08-28 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | POS operational window tracking drawer state (`register_sessions`, 510 total network rows). |
| Cash Drawer Count | Physical count entry (`cash_drawer_counts`, 504 rows) paired with `register_reconciliations` (504 rows). |
| Z-Report | POS end-of-day register closing report (`pos_s08_z_reports`, 54 rows; network `pos_z_reports`, 458 rows). |
| Sanitation Check | Daily food safety and hygiene audit entry (`sanitation_checks`, 448 rows). |

## Bespoke Metrics & Thresholds

- **s08 Ticket Average**: Gross ticket revenue divided by tickets = $11.42 ($26,916.60 across 2,356 rows in `pos_s08_tickets`).
- **s08 Item Average**: Line item gross divided by lines = $4.53 ($27,713.40 across 6,117 rows in `pos_s08_ticket_items`).
- **s08 Tender Average**: Tender gross divided by tenders = $12.61 ($28,695.27 across 2,276 rows in `pos_s08_tenders`).
- **Network Cash Variance**: Sum of `int_cash_variances` = $-32.00 across 360 records (average $-0.09 per session).
- **Grinder Calibration Range**: `grinder_calibrations` parameter window spans 15.0 to 38.0 across 450 log entries.

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `pos_s08_z_reports` | Reconciled end-of-day register closure (54 rows, 2026-08-01 to 2026-08-27) | Yes |
| `pos_sync_errors` | Unresolved POS batch upload synchronization failure (13 rows) | No |
| `quality_holds` | Quarantined inventory hold status (0 rows in system) | No |
| `ops_mart_task_compliance` | Centralized task checklist compliance record (0 rows populated) | No |

## Reporting Caveats

- Shift execution for s08 uses template ranges 05:30 to 13:00 in America/Los_Angeles; live checklist completions must be queried via raw logs (`cash_drawer_counts`, `sanitation_checks`) because `store_tasks` and `store_task_completions` have 0 rows.
- Z-reports for s08 cover dates through 2026-08-27 (54 runs); operations on 2026-08-28 15:30:00 remain unsettled.
- Temperature and sanitation logs for s08 are tracked under global `sanitation_checks` (448 rows) and `temperature_readings` (1,793 rows), while `temperature_excursions` has 0 rows.
- Reconciled drawer counts match 1:1 with `register_reconciliations` (504 records network-wide).