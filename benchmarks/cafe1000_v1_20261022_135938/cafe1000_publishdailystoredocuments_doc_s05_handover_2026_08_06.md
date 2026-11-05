# Store s05 Shift Handover Reference Note

Simulation state as of 2026-08-06 15:30:00. Timezone: `America/Los_Angeles`. Historical register sessions and shift activity cover 2026-08-01 through 2026-08-06.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Operational transition window occurring at 13:00–15:30 between opening and closing crews. |
| Register Session | One continuous terminal drawer shift in `register_sessions`, balanced by a record in `cash_drawer_counts`. |
| Tender Reconciliation | Variance between recorded tender sums in `pos_s05_tenders` and closed `pos_s05_z_reports`. |
| Coverage Window | Shift coverage scheduled via `shift_templates` spanning 05:30 opening to 13:00 midday turnover. |

## 2. Bespoke Formulas & Thresholds

- **Session Average Ticket** = SUM(`pos_s05_tickets.total_amount`) ÷ COUNT(`pos_s05_tickets.ticket_id`). Store s05 baseline: $3,894.32 across 428 tickets ($9.10 average).
- **Session Item Multiplier** = COUNT(`pos_s05_ticket_items.item_id`) ÷ COUNT(`pos_s05_tickets.ticket_id`). Store s05 baseline: 947 items across 428 tickets (2.21 items/ticket).
- **Tender Over/Short** = SUM(`pos_s05_tenders.amount`) − SUM(`pos_s05_z_reports.gross_amount`). Store s05 cumulative: $4,146.90 tenders against 10 Z-reports.
- **Grinder Calibration Threshold** = `grinder_calibrations.setting` must remain strictly between 18.0 and 38.0 dial setting across daily dial-in checks.

## 3. Register & Shift Encodings

| Stored Value | Meaning | Counts as Active Session |
| --- | --- | --- |
| `OPEN` | Active register drawer currently processing sales tickets. | Yes |
| `CLOSED` | Completed register drawer awaiting final Z-report generation. | No |
| `RECONCILED` | Balanced against cash drawer counts and validated in Z-reports. | No |
| `SUSPENDED` | Paused mid-shift for supervisor audit or midday drawer count. | No |

## 4. Reporting Caveats

- Store s05 maintains exactly 10 historical Z-reports (`pos_s05_z_reports`) through 2026-08-05; 2026-08-06 midday records remain in unfinalized `register_sessions`.
- Network POS sync errors (2 system-wide rows in `pos_sync_errors`) delay offline drawer balances from appearing immediately in `daily_sales_summary`.
- Shift assignments in `shift_assignments` (360 company rows) match 1-to-1 with `time_punches` (360 rows) and `break_records` (360 rows); unpunched schedule gaps indicate absent coverage.
- Food safety sanitation checklists require log entries in `sanitation_checks` by 15:30:00 (Store s05 maintains 3 daily log entries on 2026-08-06).