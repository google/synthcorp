# Store s04 Opening and Closing Checklist Reference

Operational checklist controls, register reconciliations, and sanitation routines for Store s04 spanning 2026-08-01 through 2026-08-27.

## Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Mandatory pre-opening protocol verifying grinder calibrations and equipment before 05:30 shift start. |
| Z-Report Settlement | POS end-of-day register closure generating terminal totals; Store s04 logged 52 reports across the period. |
| Drawer Reconciliation | Cash drawer count balancing recorded in `register_reconciliations` against physical float. |
| Sanitation Check | Food-safety routine logged in `sanitation_checks` covering surface wipe-downs and cold storage monitoring. |

## Operational Metrics and Formulas

- **Register Settlement Variance** = `cash_drawer_counts.counted_amount` − `register_reconciliations.expected_amount`. Enterprise variance totals $-37.00 across 342 rows (mean $-0.11).
- **Grinder Calibration Setting** = `grinder_calibrations.setting_value`. Store s04 acceptable calibration range is 15.0 to 38.0.
- **Store s04 Tender Volume** = SUM(`pos_s04_tenders.amount`) across 2,069 records, settling $26,419.51 (average ticket $12.77).
- **Ticket Item Density** = COUNT(`pos_s04_ticket_items.id`) ÷ COUNT(`pos_s04_tickets.id`). Store s04 tracks 5,669 items over 2,162 tickets (2.62 items/ticket).

## Status Encodings

| Stored value | Meaning | Counts toward reconciliation |
| --- | --- | --- |
| `COMPLETED` | Checklist task or sanitation routine verified and logged. | Yes |
| `ZREL` | Operational zero-revenue or release transaction. | No |
| `OPEN` | Active register session or unfinalized shift count. | No |
| `BALANCED` | Register count variance equals $0.00 at closing. | Yes |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; opening/closing compliance must be audited via `sanitation_checks` (432 rows) and `register_reconciliations` (486 rows).
- Store s04 POS data is finalized only through 2026-08-26 across 52 Z-reports; records for 2026-08-27 remain in active staging until register cut-off.
- Shift assignments start at 05:30; checklist logs timestamped between 00:00 and 05:29 align to the previous business date's closing batch.
- `pos_s04_tickets` recorded gross revenue of $24,992.75 ($11.56 average ticket) against tender gross of $26,419.51; reconcile tips and cash variance before ledger posting.