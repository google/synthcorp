# Store s03 Shift Handover Reference

Store s03 operational window: 2026-08-01 through 2026-08-06 15:30:00 (America/Los_Angeles). Store POS baseline totals: 406 tickets ($3,785.44), 911 ticket items ($3,900.00), 387 tenders ($4,011.68), and 10 Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Handover | Midday operational transfer between morning opening (05:30) and afternoon coverage. |
| Z-Report | Final end-of-shift register balancing report (`pos_s03_z_reports`). |
| Tender | Completed transaction payment line in `pos_s03_tenders`. |
| Shift Assignment | Scheduled staff assignment row in `shift_assignments` tied to `shift_templates`. |

## 2. Metrics & Formulas

- **Average Ticket Value** = SUM(`pos_s03_tickets.amount`) ÷ COUNT(`ticket_id`). Store s03 average is $9.32 across 406 tickets.
- **Item Attachment Rate** = COUNT(`pos_s03_ticket_items.item_id`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Store s03 rate is 2.24 items per ticket (911 items ÷ 406 tickets).
- **Tender Variance** = SUM(`pos_s03_tenders.amount`) − SUM(`pos_s03_tickets.amount`). Closed tender gross is $4,011.68 versus ticket gross of $3,785.44.
- **Shift Punch Compliance** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`). Network ratio is 1.0 (360 punches across 360 assignments).

## 3. Reporting Caveats

- Closed Z-reports for s03 cover 2026-08-01 through 2026-08-05 (10 reports); midday sessions active at simulation timestamp 2026-08-06 15:30:00 remain unclosed.
- Network register reconciliations balance 1:1 across 108 `register_sessions`, 108 `cash_drawer_counts`, and 108 `register_reconciliations` over 18 `registers`.
- Shift templates across 20 store locations operate between 05:30 and 13:00 for morning/midday blocks across 112 employees and 6 job roles.
- Tender count (387 lines, average $10.37) differs from ticket count (406 lines, average $9.32); do not use tender row counts to proxy ticket footfall.