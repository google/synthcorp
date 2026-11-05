# Store s08 Opening and Closing Operational Reference

Operational parameters for store s08 register reconciliations, equipment calibrations, and sanitation routines spanning 2026-08-01 through 2026-08-06.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Float | Starting cash drawer verification recorded in `cash_drawer_counts` prior to first transaction. |
| Z-Report | Final end-of-day register settlement entry logged in `pos_s08_z_reports`. |
| Sanitation Routine | Health compliance inspection entries captured in `sanitation_checks` (96 systemwide records). |
| Grinder Calibration | Espresso burr setting logged in `grinder_calibrations`; calibrated between 18.0 and 38.0. |

## 2. Bespoke Metric Formulas and Thresholds

- **Tender Variance** = SUM(`pos_s08_tenders.amount`) − SUM(`pos_s08_z_reports.total_amount`). Target variance is $0.00 across all register sessions.
- **Average Ticket Value** = SUM(`pos_s08_tickets.total`) ÷ COUNT(`pos_s08_tickets.id`). Operational baseline for s08 is $9.03 across 436 tickets ($3,936.38 gross).
- **Average Item Price** = SUM(`pos_s08_ticket_items.amount`) ÷ COUNT(`pos_s08_ticket_items.id`). Operational baseline for s08 is $4.29 across 949 items ($4,069.00 gross).
- **Average Tender Amount** = SUM(`pos_s08_tenders.amount`) ÷ COUNT(`pos_s08_tenders.id`). Operational baseline for s08 is $9.91 across 419 tenders ($4,152.56 gross).

## 3. Checklist Shift Encodings

| Stored value | Meaning | Validates settlement |
| --- | --- | --- |
| `05:30` | Earliest opening shift template template window (`shift_templates`). | No |
| `13:00` | Latest turnover/closing shift template template window (`shift_templates`). | No |
| `pos_s08_z_reports` | End-of-day register closing report (10 rows, 2026-08-01 to 2026-08-05). | Yes |
| `register_reconciliations` | Dual-session verification records (108 chainwide rows). | Yes |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` have 0 rows; task auditing relies directly on `sanitation_checks`, `temperature_readings` (384 chain rows), and `grinder_calibrations` (96 chain rows).
- POS terminal z-reports for store s08 cover 2026-08-01 through 2026-08-05 (10 rows); August 6 closing settlement is unbatched as of the 2026-08-06 15:30:00 timestamp.
- Store s08 ticket counts (436 tickets, $3,936.38) do not reconcile 1:1 with tenders (419 tenders, $4,152.56) due to multi-item consolidation and tip adjustments.