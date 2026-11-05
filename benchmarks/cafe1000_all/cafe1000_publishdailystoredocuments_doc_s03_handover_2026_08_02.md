# Store s03 Shift Handover Reference

Handover state for store s03 as of 2026-08-02 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Handover Session | Active `register_sessions` interval prior to midday drawer reconciliation. |
| Z-Report | POS end-of-day settlement batch stored in `pos_s03_z_reports`. |
| Tender Capture | Payment settlement row stored in `pos_s03_tenders`. |
| Shift Coverage | Ratio of scheduled `shift_assignments` fulfilled by `time_punches`. |

## 2. Metrics & Formulas

- **Average Ticket** = SUM(`pos_s03_tickets.amount`) ÷ COUNT(`ticket_id`). Store s03 baseline is $9.29 across 92 tickets ($854.34 total).
- **Item Sales Total** = SUM(`pos_s03_ticket_items.amount`). Store s03 logged $876.75 across 210 items (average $4.17 per item).
- **Tendered Revenue** = SUM(`pos_s03_tenders.amount`). Store s03 logged $919.39 across 90 tender records (average $10.22 per tender).
- **Shift Punch Ratio** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`). Scheduled shifts align 1:1 with time punches.

## 3. Register & Session Encodings

| Stored value | Meaning | Included in Audit |
| --- | --- | --- |
| `OPEN` | Active register session in `register_sessions` awaiting midday swap. | Yes |
| `CLOSED` | Completed session paired with a count in `cash_drawer_counts`. | Yes |
| `RECONCILED` | Verified against `register_reconciliations` and drawer balancing. | Yes |
| `VOID` | Voided transaction or line item tracked in `receipt_voids` (chain volume: 31). | No |

## 4. Reporting Caveats

- `pos_s03_z_reports` records exactly 2 entries, both dated 2026-08-01; no Z-report is generated until evening closing.
- Total tender records (`pos_s03_tenders` = 90) differ from tickets (`pos_s03_tickets` = 92) due to multi-item or pending receipts.
- Shift templates range between 05:30 and 13:00; midday relief rolls over at 13:00.
- All operating hours and punch records are logged in America/Los_Angeles local time.