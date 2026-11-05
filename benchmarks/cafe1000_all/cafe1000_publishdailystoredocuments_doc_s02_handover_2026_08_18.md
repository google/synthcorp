# Store s02 Shift Handover Reference Note

Simulation timestamp: 2026-08-18 15:30:00 (America/Los_Angeles). Store s02 cumulative POS metrics reflect 2,132 tickets ($22,475.18), 5,144 ticket items ($23,198.50), 2,049 tenders ($23,814.62), and 51 Z-reports through 2026-08-17.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Continuous open drawer cycle in `register_sessions`, balanced by `cash_drawer_counts` and verified in `register_reconciliations`. |
| Midday Handover | Operational shift change evaluated between morning templates (`05:30`) and afternoon templates (`13:00`) from `shift_templates`. |
| Shift Variance | Discrepancy between logged drawer totals and expected settlement stored in `int_cash_variances`. |
| Z-Report Run | Formal end-of-day register closure recorded in `pos_s02_z_reports` (51 historical runs). |

## 2. Metrics & Formulas

- **Cash Drawer Variance** = `actual_amount` - `expected_amount` from `cash_drawer_counts`; flagged when variance exceeds ±$5.00 (`int_cash_variances` records 180 total network entries summing to -$21.00).
- **Item Attach Rate** = COUNT(`pos_s02_ticket_items.item_id`) ÷ COUNT(`pos_s02_tickets.ticket_id`); s02 lifetime baseline is 2.41 items/ticket (5,144 items / 2,132 tickets).
- **Tender Balancing Ratio** = SUM(`pos_s02_tenders.amount`) ÷ SUM(`pos_s02_tickets.total_amount`); store s02 totals $23,814.62 tendered across 2,049 payments against $22,475.18 gross ticket value.
- **Staffing Coverage** = COUNT(DISTINCT `time_punches.employee_id`) ÷ COUNT(DISTINCT `shift_assignments.employee_id`) per scheduled interval from `shift_templates`.

## 3. Register & Shift Encodings

| Stored value | Meaning | Counts toward active coverage |
| --- | --- | --- |
| `OPEN` | Active drawer session in `register_sessions`. | Yes |
| `CLOSED` | Completed session pending reconciliation. | No |
| `RECONCILED` | Finalized session verified in `register_reconciliations`. | No |
| `SUSPENDED` | Temporarily locked during midday cash counts. | Yes |

## 4. Reporting Caveats

- POS batch tables (`pos_s02_tickets`, `pos_s02_z_reports`) capture completed days through 2026-08-17; open midday activity for 2026-08-18 up to 15:30:00 resides in live `register_sessions`.
- Tender amounts in `pos_s02_tenders` ($23,814.62) exceed ticket lines due to tips and split tenders; do not sum tenders to compute gross sales.
- Time punch checks must pair `shift_assignments` (1,107 network rows) with `time_punches` (1,107 network rows) across the operational window 2026-08-01 to 2026-08-18.
- Shift scheduling timestamps must be localized to `America/Los_Angeles` before evaluating meal breaks in `break_records`.