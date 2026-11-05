# Store s05 Checklist & Register Settlement Reference

Operational checklist execution and register reconciliation for store s05 through simulation timestamp 2026-08-25 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning procedure preceding shift templates (earliest 05:30), covering refrigeration temperature checks and initial drawer verify. |
| Closing Checklist | Evening settlement procedure closing active shift templates (window through 13:00), equipment wipe-down, and store lockup. |
| Z-Report Settlement | POS end-of-day register closure (`pos_s05_z_reports`) balancing drawer cash to recorded tenders. Exactly 2 runs per operational day. |
| Sanitation Check | Food safety and area hygiene audit logged in `sanitation_checks` across opening, midday, and closing intervals. |

## 2. Bespoke Metrics & Thresholds

- **Net Ticket Revenue** = SUM(`pos_s05_tickets.gross_amount`); store s05 generated $23,684.02 across 2,064 tickets with an average ticket of $11.47.
- **Ticket Item Line Gross** = SUM(`pos_s05_ticket_items.amount`); store s05 accumulated $24,338.25 across 5,349 line items, averaging $4.55 per item.
- **Tender Settlement Volume** = SUM(`pos_s05_tenders.amount`); store s05 cleared 1,998 tender records totaling $25,132.34, averaging $12.58 per tender.
- **Cash Drawer Variance** = SUM(`pos_tenders.amount`) − SUM(`cash_drawer_counts.cash_amount`); systemwide variance logged across 306 `int_cash_variances` records is $-29.00 (mean $-0.09).

## 3. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows despite 12 `store_task_templates`; opening and closing compliance must be audited using `pos_s05_z_reports` (48 rows), `register_reconciliations` (450 rows), and `sanitation_checks` (400 rows).
- Operational windows differ across audit sources: `pos_s05_z_reports` spans 2026-08-01 to 2026-08-24, whereas `cash_drawer_counts`, `register_reconciliations`, and `sanitation_checks` extend through 2026-08-25.
- Simulation cut-off is 2026-08-25 15:30:00; closing checklist verifications and terminal Z-reports for 2026-08-25 post-15:30 are not yet recorded.
- Tender settlements ($25,132.34 across 1,998 tenders) exceed ticket gross revenue ($23,684.02 across 2,064 tickets) due to recorded tips, over-tendering, and split-tender flows.