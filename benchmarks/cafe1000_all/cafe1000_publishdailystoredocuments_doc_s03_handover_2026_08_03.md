# Store s03 Shift Handover Reference Note

Store s03 operational snapshot through 2026-08-03 15:30:00 across 162 tickets, 373 line items, 158 tenders, and 4 completed Z-reports.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS drawer assignment tracked in `register_sessions`, balanced via `cash_drawer_counts`. |
| Z-Report | Final end-of-day register closure record in `pos_s03_z_reports`, summarizing settled tenders. |
| Shift Assignment | Scheduled partner roster slot from `shift_assignments` matching opening (`05:30`) or midday (`13:00`) `shift_templates`. |
| Midday Handover | Transition checkpoint at 15:30:00 reconciling morning session tenders against active drawers. |

## Bespoke Metrics

- **Midday Gross Ticket Sales** = SUM(`pos_s03_tickets.total_amount`); totals $1,559.00 across 162 records (average ticket: $9.62).
- **Tender Realization Variance** = SUM(`pos_s03_tenders.amount`) − SUM(`pos_s03_tickets.total_amount`); evaluates $1,675.56 against $1,559.00 ($116.56 variance across 158 tenders).
- **Item Sales Value** = SUM(`pos_s03_ticket_items.price`); totals $1,599.00 across 373 items (average item price: $4.29).
- **Labor Punch Execution Rate** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.shift_id`); strictly 1.0 (181 punches across 181 assignments chain-wide).

## Status Encodings

| Stored value | Meaning | Counts toward handover |
| --- | --- | --- |
| `OPEN` | Active register session accepting transactions at midday handover. | Yes |
| `CLOSED` | Balanced session finalized with a completed count in `cash_drawer_counts`. | Yes |
| `RECONCILED` | Terminal session certified in `register_reconciliations` (54 network-wide). | Yes |
| `VOID` | Cancelled order line logged in `receipt_voids` (46 occurrences network-wide). | No |

## Reporting Caveats

- `pos_s03_z_reports` contains 4 closed records spanning 2026-08-01 through 2026-08-02; 2026-08-03 remains open until evening close.
- 158 tender records exist for 162 tickets; remaining transactions reflect un-tendered or pending register drafts.
- Shift assignments and breaks are tied 1:1 (181 `shift_assignments` to 181 `break_records`); missing breaks indicate untracked midday floor exceptions.
- Network register sessions total 54 across 18 physical terminals; store s03 maintains dedicated local registers within this pool.