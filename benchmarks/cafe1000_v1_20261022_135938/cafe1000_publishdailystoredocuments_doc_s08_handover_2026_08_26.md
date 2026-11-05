# Store s08 Shift Handover Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active register run logged in `register_sessions` (474 system-wide rows, 2026-08-01 to 2026-08-26). |
| Z-Report | Final balancing record generated per register in `pos_s08_z_reports` (50 store records, 2026-08-01 to 2026-08-25). |
| Drawer Reconciliation | Cash audit balancing stored across `cash_drawer_counts` and `register_reconciliations` (468 records each). |
| Shift Template | Scheduled staffing boundary spanning from 05:30 opening to 13:00 midday coverage in `shift_templates`. |

## Metrics & Thresholds

- **Store s08 Ticket Average** = SUM(`pos_s08_tickets.total_amount`) ÷ COUNT(`pos_s08_tickets.ticket_id`); baseline is $11.28 ($24,804.11 across 2,199 tickets).
- **Line Item Yield** = SUM(`pos_s08_ticket_items.amount`) ÷ COUNT(`pos_s08_ticket_items.item_id`); baseline is $4.52 ($25,538.90 across 5,647 items).
- **Tender Realization** = SUM(`pos_s08_tenders.amount`) ÷ COUNT(`pos_s08_tenders.tender_id`); baseline is $12.45 ($26,433.71 across 2,123 tenders).
- **Grinder Calibration Boundary** = `grinder_calibrations.setting`; valid operational threshold must remain between 15.0 and 38.0.

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `OPEN` | Unclosed session in `register_sessions`; drawer actively accepting midday sales | Yes |
| `CLOSED` | Balanced session matched against `cash_drawer_counts` and `pos_s08_z_reports` | Yes |
| `RECONCILED` | Register audit confirmed in `register_reconciliations` without discrepancy | Yes |

## Reporting Caveats

- As of simulation timestamp 2026-08-26 15:30:00, `view_food_safety_log_summary_2026_08_26` contains 0 rows logged.
- `pos_s08_z_reports` only store historical closed shifts through 2026-08-25 (50 runs); live 2026-08-26 registers remain unposted until close.
- Coverage calculations join `shift_assignments`, `time_punches`, and `break_records` (1,577 records each, earliest 2026-08-01).
- Store s08 tender receipts ($26,433.71 across 2,123 records) exceed ticket totals ($24,804.11 across 2,199 records) due to tips and split tenders.