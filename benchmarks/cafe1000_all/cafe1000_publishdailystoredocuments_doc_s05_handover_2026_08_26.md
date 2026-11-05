# Store s05 Shift Handover Reference Note

Store s05 shift handover reference covering register sessions, staffing coverage, and midday operational metrics as of 2026-08-26 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | POS terminal shift lifecycle record in `register_sessions` (474 rows network-wide, 2026-08-01 to 2026-08-26). |
| Cash Drawer Count | Physical drawer tally row in `cash_drawer_counts` (468 records) taken at handover or close. |
| Z-Report | Final end-of-day register reconciliation export stored in `pos_s05_z_reports` (50 rows for store s05). |
| Midday Handover | Operational shift change between morning (open 05:30) and afternoon shifts (closing 13:00 template start). |

## Bespoke Metrics & Formulas

- **Store s05 Average Ticket** = SUM(`pos_s05_tickets.amount`) ÷ COUNT(`pos_s05_tickets.ticket_id`) = $24,865.93 ÷ 2,146 = $11.59.
- **Store s05 Items Per Ticket** = COUNT(`pos_s05_ticket_items.item_id`) ÷ COUNT(`pos_s05_tickets.ticket_id`) = 5,607 ÷ 2,146 = 2.61 items/ticket (Gross: $25,552.85).
- **Store s05 Tender Conversion** = SUM(`pos_s05_tenders.amount`) ÷ COUNT(`pos_s05_tenders.tender_id`) = $26,414.70 ÷ 2,077 = $12.72.
- **Shift Labor Attendance Rate** = COUNT(`time_punches`) ÷ COUNT(`shift_assignments`) = 1,577 ÷ 1,577 = 100.0% scheduled coverage.

## Status Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `pos_s05_z_reports` | Completed terminal settlement batch (50 reports recorded 2026-08-01 to 2026-08-25). | Yes (Reconciled) |
| `cash_drawer_counts` | Completed physical till audit (468 store counts across system). | Yes (Drawer Valid) |
| `register_reconciliations` | Finalized session balancing entry (468 balanced sessions). | Yes (Balanced) |
| `pos_sync_errors` | Unresolved register POS integration error (11 system errors logged). | No (Requires Ops Review) |

## Reporting Caveats

- Store s05 daily Z-reports in `pos_s05_z_reports` span through 2026-08-25 (50 runs); active sessions on 2026-08-26 remain open until close.
- Food safety sanitation logs (`view_food_safety_log_summary_2026_08_26`) reflect 0 midday entries as of 15:30:00 simulation time.
- Grinder calibration values across equipment range from 15.0 to 38.0; inspect prior to peak afternoon handovers.
- Net cash variances across `int_cash_variances` total -$38.00 across 324 records; apply discrepancy checks against drawer counts.