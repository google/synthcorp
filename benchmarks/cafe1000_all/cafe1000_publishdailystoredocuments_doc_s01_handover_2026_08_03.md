# Store s01 Shift Handover Reference

Operational state for store s01 as of 2026-08-03 15:30:00. Store totals record 278 tickets ($2,669.83 gross, $9.60 average ticket), 634 ticket items ($2,750.00), and 271 tender rows ($2,856.62).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Session Handover | Transition of open `register_sessions` at the 13:00 `shift_templates` interval. |
| Drawer Reconciliation | Cash count logged in `cash_drawer_counts` matched against `register_reconciliations`. |
| Tender Discrepancy | Net difference between tender capture in `pos_s01_tenders` and `pos_s01_tickets`. |
| Shift Coverage | Validated pairing of `shift_assignments` against recorded `time_punches`. |

## 2. Metric Formulas & Operational Thresholds

- **Ticket Value** = SUM(`pos_s01_tickets.total`) ÷ COUNT(`pos_s01_tickets.ticket_id`); store s01 sits at $9.60 across 278 tickets.
- **Item Value Ratio** = SUM(`pos_s01_ticket_items.price`) ÷ COUNT(`pos_s01_ticket_items.item_id`); s01 average is $4.34 across 634 items.
- **Tender Variance** = SUM(`pos_s01_tenders.amount`) − SUM(`pos_s01_tickets.total`); s01 variance is +$186.79 ($2,856.62 tenders vs $2,669.83 tickets).
- **Staffing Coverage Rate** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`); network parity requires 1.00 (181 punches on 181 assignments).

## 3. Register Session Status Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `OPEN` | Active register accepting tenders; drawer actively balancing. | Yes |
| `CLOSED` | Completed register run; finalized with a Z-report entry. | Yes |
| `RECONCILED` | Drawer balanced; paired to `register_reconciliations` row. | Yes |
| `SUSPENDED` | Paused session during terminal config or staff handover. | No |

## 4. Reporting Caveats

- `pos_s01_z_reports` contains 6 completed runs spanning 2026-08-01 to 2026-08-02; August 3 midday runs remain in active `register_sessions` status.
- Recorded tenders ($2,856.62) exceed ticket revenue ($2,669.83) due to tips pooled under `tip_pools` ($3,660.39 across 24 network runs).
- Earliest opening template starts at 05:30 and midday relief transitions at 13:00; simulation cutoff is 2026-08-03 15:30:00.