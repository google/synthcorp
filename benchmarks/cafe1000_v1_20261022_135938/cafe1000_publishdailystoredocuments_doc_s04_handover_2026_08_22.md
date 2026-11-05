# Store s04 Shift Handover Reference Note

Simulation date 2026-08-22 15:30:00. Store s04 cumulative activity: 1,758 tickets ($19,412.15 gross sales), 4,434 ticket items, 1,683 tenders ($20,511.93), and 42 Z-reports logged through 2026-08-21.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Station operating window in `register_sessions` bounded by open/close timestamps. |
| Z-Report | Final daily register settlement stored in `pos_s04_z_reports`. |
| Midday Handover | Shift exchange transitioning between morning (`05:30`) and afternoon (`13:00`) `shift_templates`. |
| Drawer Variance | Discrepancy between counted drawer cash in `cash_drawer_counts` and system totals in `register_reconciliations`. |

## Bespoke Metrics & Thresholds

- **Average Ticket Amount** = SUM(`pos_s04_tickets.total_amount`) ÷ COUNT(`pos_s04_tickets`); s04 baseline is $11.04 ($19,412.15 across 1,758 tickets).
- **Item Attach Ratio** = COUNT(`pos_s04_ticket_items`) ÷ COUNT(`pos_s04_tickets`); s04 operational rate is 2.52 items/ticket (4,434 items ÷ 1,758 tickets).
- **Average Item Price** = SUM(`pos_s04_ticket_items.amount`) ÷ COUNT(`pos_s04_ticket_items`); baseline is $4.51 ($19,999.10 gross).
- **Drawer Variance Flag** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`; alerts if absolute variance > $0.00 across 396 network drawer counts.

## Status Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `OPEN` | Active register session in `register_sessions`; open shift drawers. | Yes |
| `CLOSED` | Balanced register session paired with `register_reconciliations`. | Yes |
| `RECONCILED` | Terminal batch finalized with matching Z-report entry. | Yes |
| `SUSPENDED` | Session locked or halted during drawer transition. | No |

## Reporting Caveats

- `pos_s04_z_reports` covers 42 historical closing batches from 2026-08-01 through 2026-08-21; the active 2026-08-22 midday session is open.
- The 6-record delta between `register_sessions` (402 rows) and `register_reconciliations` (396 rows) represents ongoing unclosed network drawer sessions.
- Tenders in `pos_s04_tenders` ($20,511.93 over 1,683 records) exceed ticket totals by $1,099.78 due to pre-settlement tips and tender splits.
- Store staffing coverage is mapped across 9 `shift_templates` spanning 05:30 to 13:00; time tracking aligns to 1,349 punches and break records.