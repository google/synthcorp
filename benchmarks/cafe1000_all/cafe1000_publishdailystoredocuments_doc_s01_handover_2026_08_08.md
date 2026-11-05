# Store s01 Shift Handover Reference Note

Operational window 2026-08-01 through 2026-08-08 (as of 15:30:00). Store s01 recorded 918 tickets, 2,049 ticket items, 888 tenders, and 21 Z-reports (`pos_s01_z_reports` through 2026-08-07).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | A discrete operational window in `register_sessions` (144 chain-wide rows) paired with a drawer count and reconciliation. |
| Midday Handover | Midday shift transfer executed at 13:00 per `shift_templates` (window 05:30–13:00). |
| POS Tender | Completed transaction payment in `pos_s01_tenders` ($9,163.31 total across 888 tenders). |
| Z-Report | End-of-day register closure record in `pos_s01_z_reports` balancing gross POS export tallies. |

## 2. Bespoke Metrics & Thresholds

- **Store s01 Average Ticket** = SUM(`pos_s01_tickets.amount`) ÷ COUNT(`pos_s01_tickets.id`). Ground-truth baseline is $9.39 ($8,616.56 across 918 tickets).
- **Store s01 Item Price Average** = SUM(`pos_s01_ticket_items.amount`) ÷ COUNT(`pos_s01_ticket_items.id`). Handover baseline is $4.33 ($8,870.50 across 2,049 items).
- **Register Tender Realization** = SUM(`pos_s01_tenders.amount`) ÷ COUNT(`pos_s01_tenders.id`). Handover baseline is $10.32 per tender.
- **Drawer Discrepancy Flag** = ABS(`cash_drawer_counts.closing_cash` − `register_reconciliations.expected_cash`). Threshold is > $0.00; flagged rows require manager sign-off.

## 3. Status Encodings

| Stored value | Meaning | Included in Store Sales |
| --- | --- | --- |
| `ACTIVE` | Register terminal currently open for transactions. | Yes |
| `CLOSED` | Register terminal balanced with reconciliation filed. | Yes |
| `ZREL` | Released member state recorded in loyalty audits. | Yes |
| `VOID` | Voided line item or ticket in `pos_voids_raw` / `receipt_voids`. | No |

## 4. Reporting Caveats

- `pos_s01_z_reports` contains 21 batches ending 2026-08-07; midday shift reporting on 2026-08-08 relies directly on unbatched tickets in `pos_s01_tickets`.
- Chain-wide sync issues affect 2 events recorded in `pos_sync_errors`; check staging tables prior to final reconciliation.
- Store staffing punch tracking contains 477 records in `time_punches` and 477 in `break_records`; unclosed midday meal breaks suppress shift completion tags.
- Online pickup dispatches (1,723 chain records) do not route through store registers and must be excluded from terminal drawer balance counts.