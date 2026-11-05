# Store s07 Opening and Closing Checklist Reference

Operational procedures for store s07 covering opening routines, register reconciliation, and closing sanitation audits across the 2026-08-01 to 2026-08-17 operational window.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning preparation tasks logged before trade; validates equipment readiness and opening cash float. |
| Z-Report | POS end-of-day settlement batch in `pos_s07_z_reports` finalizing daily register balancing. |
| Register Reconciliation | Comparison of `cash_drawer_counts` against registered session tender amounts. |
| Sanitation Check | Food safety and cleaning verification record logged in `sanitation_checks`. |

## 2. Bespoke Metrics

- **Register Settlement Total** = SUM(`pos_s07_tenders.amount`); Store s07 totaled $15,023.26 across 1,291 records (mean $11.64).
- **Average Ticket Value** = SUM(`pos_s07_tickets.total`) ÷ COUNT(`pos_s07_tickets.ticket_id`); Store s07 benchmark is $10.55 ($14,135.61 across 1,340 tickets).
- **Item Average Gross** = SUM(`pos_s07_ticket_items.amount`) ÷ COUNT(`pos_s07_ticket_items.item_id`); Store s07 baseline is $4.50 ($14,545.50 across 3,230 lines).
- **Drawer Settlement Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`; closing tolerance threshold is $0.00.

## 3. Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `CLOSED` | Shift finalized; Z-report generated (32 batches in `pos_s07_z_reports`). | Yes |
| `OPEN` | Shift or drawer session currently active during operating hours. | No |
| `VERIFIED` | Safe sanitation check completed without temperature excursion. | Yes |
| `FLAGGED` | Reconciliation variance detected in `int_cash_variances`. | No |

## 4. Reporting Caveats

- Store s07 has exactly 32 rows in `pos_s07_z_reports` spanning 2026-08-01 through 2026-08-16 (two sessions per day).
- Tables `store_tasks` and `store_task_completions` contain 0 rows; checklist verification must be joined through `sanitation_checks` (272 chain records) and `pos_s07_z_reports`.
- Tender total ($15,023.26) exceeds net ticket sales ($14,135.61) due to tips and card processing adjustments.
- Reporting runs as of 2026-08-17 15:30:00 reflect partial intraday data; August 17 closing checklists and Z-reports are unposted.