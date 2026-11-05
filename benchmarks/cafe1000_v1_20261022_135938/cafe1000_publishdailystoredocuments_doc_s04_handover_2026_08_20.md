# Store s04 Shift Handover Reference Note

Simulation state as of 2026-08-20 15:30:00 across corporate store network (`stores` total: 26). POS store partition `pos_s04_tickets` records 1,580 tickets ($17,127.67 gross revenue, avg ticket $10.84) and 38 Z-reports through 2026-08-19.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Handover Session | Active POS drawer state bounded by `register_sessions` and balanced via `cash_drawer_counts`. |
| Midday Handover | Midday operational transition covering morning shift closure (05:30–13:00) into afternoon coverage. |
| Z-Report | Final end-of-day register reconciliation record stored in `pos_s04_z_reports` (`pos_z_reports`). |
| Tender Split | Ticket payment recorded across multiple rows in `pos_s04_tenders` (1,511 records totaling $18,098.50). |

## 2. Metrics & Operational Thresholds

- **Ticket Average** = SUM(`pos_s04_tickets.gross_amount`) / COUNT(`pos_s04_tickets.id`). S04 baseline is $10.84 across 1,580 tickets.
- **Drawer Discrepancy** = `cash_drawer_counts.actual_amount` - `cash_drawer_counts.expected_amount` (tracked in `int_cash_variances`, network total $-26.00 across 216 records).
- **Line Item Multiplier** = COUNT(`pos_s04_ticket_items.id`) / COUNT(`pos_s04_tickets.id`). S04 baseline is 2.48 items/ticket (3,912 items across 1,580 tickets).
- **Modifier Attach Rate** = COUNT(`receipt_line_modifiers.id`) / COUNT(`receipt_lines.id`) (network: 27,290 modifiers across 38,180 receipt lines, averaging $0.73 per modifier).

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `COMPLETED` | Fully tendered ticket in `pos_s04_tickets` / `fct_receipts`. | Yes |
| `VOID` | Cancelled ring stored in `receipt_voids` (network count: 302). | No |
| `REFUND` | Drawer payout returned to customer (`refunds`: 40 rows, $264.00). | No |
| `ZREL` | Released member loyalty balance flag in `member_zrel_count_2026_08_20`. | No |

## 4. Reporting Caveats

- Shift handover logs reflect completed Z-reports through 2026-08-19; 2026-08-20 intraday transactions remain in active `register_sessions` until end-of-day reconciliation.
- Staffing roster assignments in `shift_assignments` (1,233 rows) must join `time_punches` (1,233 rows) via employee ID to evaluate punch variance against the 05:30–13:00 template.
- Tender total ($18,098.50 across 1,511 rows) exceeds gross sales ($17,127.67) due to tip inclusions and over-tenders logged in `pos_s04_tenders`.
- Sync validation errors (`pos_sync_errors`: 9 rows) require manual review against `cash_drawer_counts` before finalizing accounting transfers.