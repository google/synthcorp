# Store s07 Opening & Closing Checklist Reference

Operational compliance baseline covering register settlement, sanitation logs, and daily readiness for location `s07`. Simulation timestamp: 2026-08-21 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning readiness routine starting at `05:30` shift template; requires temperature validation and dial-in calibration. |
| Z-Report | Final end-of-day register closure report generated via `pos_z_reports` / `pos_s07_z_reports`. |
| Sanitation Check | Routine operational audit recorded in `sanitation_checks` (336 chain-wide records, 2026-08-01 to 2026-08-21). |
| Cash Variance | Difference recorded in `int_cash_variances` between drawer count and terminal tenders. |

## Bespoke Metric Formulas & Thresholds

- **Grinder Calibration Setting**: Raw setting value in `grinder_calibrations`; must remain between `15.0` and `38.0`.
- **Drawer Settlement Discrepancy**: `cash_drawer_counts.counted_amount` − `register_reconciliations.expected_amount`. Chain variance across 234 records totals `$-18.00` (average `$-0.08` per count).
- **Store s07 Average Ticket**: Total gross revenue ÷ ticket count = `$18,233.88` ÷ `1688` = `$10.80` from `pos_s07_tickets`.
- **Store s07 Tender Coverage**: Sum of `pos_s07_tenders.amount` (`$19,409.19` across 1,628 tenders) vs ticket items (`$18,752.75` across 4,141 items).

## Status and Verification Encodings

| Stored Value | Meaning | Counts for Audit |
| --- | --- | --- |
| `ACTIVE_L2` | Active operational tier for register equipment and terminals. | Yes |
| `ZREL` | Completed settlement release flag validated in daily audit counts. | Yes |
| `COMPLETED` | Fully executed sanitation log or checklist entry. | Yes |
| `VOID` | Voided transaction logged in `pos_voids_raw` (283 rows chain-wide). | No |

## Reporting Caveats

- `pos_s07_z_reports` contains 40 closing settlement records spanning 2026-08-01 through 2026-08-20; 2026-08-21 is active/unsettled as of the simulation cutoff.
- `store_tasks` and `store_task_completions` currently contain 0 rows; task auditing relies on `sanitation_checks` (336 rows), `temperature_readings` (1,345 rows), and `grinder_calibrations` (338 rows).
- Void counts on store s07 tickets are decoupled from refunds (`refunds` total 40 records, `$264.00` across all 26 stores).
- Health inspections reflect 1 audit on 2026-08-10 with 3 logged `inspection_findings`.