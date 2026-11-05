# Store s01 Shift Handover Reference

Operational state for Store s01 through 2026-08-26 15:30:00 (America/Los_Angeles).

## 1. Handover Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS operating period logged in `register_sessions` (474 rows system-wide, 2026-08-01 to 2026-08-26). |
| Cash Reconcile | Balance comparison between `cash_drawer_counts` (468 records) and tender cash totals. |
| Z-Report | End-of-day register closure; 75 batches stored in `pos_s01_z_reports` (2026-08-01 to 2026-08-25). |
| Midday Window | Shift rotation between morning template (05:30) and midday changeover (13:00). |

## 2. Bespoke Formulas & Thresholds

- **Cash Variance** = `actual_amount` − `expected_amount` from `cash_drawer_counts`. Midday threshold: flag manager review if absolute variance ≠ $0.00.
- **Ticket Item Depth** = COUNT(`item_id`) ÷ COUNT(`ticket_id`) from `pos_s01_ticket_items` (8,413 rows) and `pos_s01_tickets` (3,216 rows); Store s01 baseline is 2.62.
- **Average Ticket Value** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s01_tickets`; benchmark is $11.55 across $37,139.19 gross.
- **Labor Schedule Adherence** = COUNT(`punch_id`) ÷ COUNT(`shift_assignment_id`) from `time_punches` vs `shift_assignments` (1,577 records); store target is 1.00.

## 3. Register & Session Status Encodings

| Stored value | Meaning | Counts toward shift sales |
| --- | --- | --- |
| `OPEN` | Active register session currently processing customer receipts. | Yes |
| `CLOSED` | Completed session with recorded `cash_drawer_counts`. | Yes |
| `RECONCILED` | Reconciled against terminal journals and bank totals. | Yes |
| `SUSPENDED` | Temporarily halted during drawer changeover; no tenders permitted. | No |

## 4. Reporting Caveats

- `pos_s01_z_reports` contains 75 closed daily reports through 2026-08-25; the 2026-08-26 midday handover reflects unfinalized intraday registers prior to EOD Z-batching.
- `pos_s01_tenders` (3,125 rows, $39,576.98) does not equal `pos_s01_tickets` (3,216 rows, $37,139.19) due to split payments and voided transactions.
- Shift timing and time punch records follow `America/Los_Angeles` local time, spanning opening templates at 05:30 and handover cutoffs at 13:00.
- Drawer counts at midday do not produce a Z-report; interim validations must join `cash_drawer_counts` on `session_id`.