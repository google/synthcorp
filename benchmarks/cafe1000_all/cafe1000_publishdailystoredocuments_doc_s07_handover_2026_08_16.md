# Store s07 Shift Handover Reference Note

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Continuous terminal run in `register_sessions`, balanced against `cash_drawer_counts`. |
| Z-Report | POS terminal closing summary in `pos_s07_z_reports`; 30 runs logged across 2026-08-01 to 2026-08-15. |
| Midday Handover | Operational shift change aligned to shift template cuts (morning open at 05:30, afternoon at 13:00). |
| Cash Variance | Balancing delta tracked in `register_reconciliations` between drawer tender counts and net sales. |

## 2. Metrics & Formulas

- **Average Ticket Value** = SUM(`gross_amount`) ÷ COUNT(`ticket_id`); Store s07 historical baseline is $10.47 across 1,241 tickets ($12,992.95 gross).
- **Item Attach Rate** = COUNT(`item_id`) ÷ COUNT(`ticket_id`); s07 baseline is 2.40 items per ticket (2,980 items in `pos_s07_ticket_items`).
- **Tender Capture Ratio** = SUM(`pos_s07_tenders.amount`) ÷ SUM(`pos_s07_tickets.gross_amount`); s07 total tender is $13,808.73 across 1,196 tenders.
- **Midday Labor Punch Coverage** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`); network target is 1.00 (975 punches vs 975 assignments).

## 3. Status Encodings

| Stored value | Meaning | Included in Shift Audit |
| --- | --- | --- |
| `OPEN` | Active register session prior to midday drawer swap at 15:30 simulation timestamp. | Yes |
| `RECONCILED` | Verified session matching `cash_drawer_counts` (288 rows company-wide). | Yes |
| `ZREL` | Formal terminal release recorded in `pos_s07_z_reports` (30 runs for s07). | Yes |
| `VOID` | Cancelled ticket in `receipt_voids` (240 rows company-wide); omitted from net sales. | No |

## 4. Reporting Caveats

- `pos_s07_z_reports` cover up to 2026-08-15; intra-day handover records for 2026-08-16 15:30:00 exist only in live `register_sessions`.
- All operational shift timestamps and POS audit logs operate strictly in `America/Los_Angeles` local time.
- Tender reconciliations must join `pos_s07_tenders` (1,196 records) rather than raw ticket totals to isolate split payments and tips.
- Shift change occurs at shift template boundary `13:00`; punches logged before 13:00 must not be assigned to the afternoon coverage roster.