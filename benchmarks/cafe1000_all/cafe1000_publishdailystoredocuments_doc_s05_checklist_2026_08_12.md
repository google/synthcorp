# Store s05 Opening & Closing Checklist Reference

Operational checklist rules, register settlements, and sanitation verification for store s05 across 2026-08-01 through 2026-08-12.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Task | Procedures executed before 05:30 shift template start; unpopulated in `store_tasks`. |
| Z-Report | Final end-of-day register reading stored in `pos_s05_z_reports` and `pos_z_reports`. |
| Tender Settlement | Reconciled tender batch stored in `pos_s05_tenders` totaling settled drawer revenues. |
| Sanitation Check | Food safety evaluation logged in `sanitation_checks` and `view_food_safety_log_summary_*`. |

## 2. Bespoke Metrics & Thresholds

- **Store s05 Ticket Average** = SUM(`pos_s05_tickets.gross_amount`) ÷ COUNT(`pos_s05_tickets.ticket_id`). Target is $10.21 on 918 tickets ($9,370.35 total).
- **Tender Variance** = SUM(`pos_s05_tenders.amount`) − SUM(`pos_s05_tickets.gross_amount`). Net discrepancy is $538.24 ($9,908.59 tenders vs $9,370.35 tickets).
- **Modifier Attach Rate** = COUNT(`receipt_line_modifiers.modifier_id`) ÷ COUNT(`receipt_lines.line_id`). Global baseline is 0.746 (16,188 modifiers across 21,678 lines).
- **Item Average Ticket** = SUM(`pos_s05_ticket_items.amount`) ÷ COUNT(`pos_s05_ticket_items.item_id`). Evaluated at exactly $4.43 ($9,637.50 across 2,176 lines).

## 3. Status Encodings & System Entities

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `pos_s05_z_reports` | End-of-day register settlement (22 records, 2026-08-01 to 2026-08-11). | Yes |
| `pos_s05_tickets` | Counter register tickets fulfilled (918 records, $9,370.35). | Yes |
| `pos_s05_tenders` | Tender settlement lines processed (887 records, $9,908.59). | Yes |
| `sanitation_checks` | Sanitation logs completed (192 records across chain). | No |
| `cash_drawer_counts`| Midday and closing physical drawer counts (216 chain records). | Yes |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist execution relies entirely on `sanitation_checks` (192 rows) and `pos_s05_z_reports` (22 rows).
- Operational window for `pos_s05_z_reports` and raw POS tickets closes on 2026-08-11, while simulation runtime is 2026-08-12 15:30:00.
- `int_cash_variances` records 72 rows totaling -$19.00 across the estate; do not assume zero cash variance at register reconciliation.
- Store s05 operates within the America/Los_Angeles timezone; opening routines must align with shift templates starting at 05:30.