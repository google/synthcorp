# Store s06 Opening and Closing Checklist Reference

Operational window 2026-08-01 to 2026-08-25. Store s06 tracked 2,012 tickets ($23,274.10), 1,946 tenders ($24,843.40), and 48 Z-reports.

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | POS terminal register close summary; 48 runs logged in `pos_s06_z_reports`. |
| Drawer Count | Cash verification entry; part of 450 global counts in `cash_drawer_counts`. |
| Sanitation Check | Food safety and area clean verification; 400 records in `sanitation_checks`. |
| Shift Template | Scheduled baseline roster; earliest store open template starts at 05:30 in `shift_templates`. |

## Bespoke Metric Formulas

- **Settlement Net Variance** = SUM(`pos_s06_tenders.amount`) − SUM(`pos_s06_tickets.gross_amount`). Store s06 tenders sum to $24,843.40 across 1,946 rows against ticket gross of $23,274.10 across 2,012 rows.
- **Average Item Ticket Value** = SUM(`pos_s06_ticket_items.amount`) ÷ COUNT(`pos_s06_ticket_items`). Evaluates to $4.54 across 5,275 rows ($23,973.20 total).
- **Sanitation Frequency Target** = COUNT(`sanitation_checks`) grouped by date; network logged 400 runs between 2026-08-01 and 2026-08-25.

## Status Encodings

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `ZREL` | Settlement batch released and posted | Yes |
| `OPEN` | Active drawer session pending count | No |
| `VOID` | Cancelled line or order (`pos_voids_raw`) | No |

## Reporting Caveats

- Tables `store_tasks`, `store_task_completions`, and `ops_mart_task_compliance` have 0 rows; checklist audit queries must join directly against `sanitation_checks` (400 rows) and `register_reconciliations` (450 rows).
- `pos_s06_z_reports` runs from 2026-08-01 to 2026-08-24 (48 records), whereas central `register_sessions` and `cash_drawer_counts` extend through 2026-08-25.
- Dedicated hourly tables `hourly_traffic_s06_wk1` through `hourly_traffic_s06_wk4` contain 0 rows; intra-day store traffic must be extracted from `pos_s06_tickets`.
- Temperature equipment routines do not log to `temperature_excursions` (0 rows); verify compliance via 1,601 readings in `temperature_readings`.