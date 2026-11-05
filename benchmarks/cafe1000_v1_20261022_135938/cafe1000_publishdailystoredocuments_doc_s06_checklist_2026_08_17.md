# Store s06 Opening and Closing Checklist Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning verification logged prior to shift start (05:30), covering grinder dial-in and temperature logs. |
| Z-Report | Final end-of-day register closure record in `pos_s06_z_reports`; reconciles system tallies against drawer totals. |
| Cash Reconciliation | Balance verification between physical count in `cash_drawer_counts` and system expected cash in `register_reconciliations`. |
| Sanitation Routine | Daily hygiene protocol recorded in `sanitation_checks` and equipment cold-storage monitoring in `temperature_readings`. |

## 2. Bespoke Metrics & Thresholds

- **Cash Variance** = `cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`; tracked across 162 network variance records totaling `$-15.00` (average `$-0.09`).
- **Grinder Calibration Range** = `grinder_calibrations.setting_value` must record within operational limits of 15.0 to 38.0 during opening dial-in.
- **Store s06 Item Density** = COUNT(`pos_s06_ticket_items.item_id`) ÷ COUNT(`pos_s06_tickets.ticket_id`); baseline is 2.43 items/ticket (3,261 items across 1,341 tickets).
- **Average Tender Settlement** = SUM(`pos_s06_tenders.amount`) ÷ COUNT(`pos_s06_tenders.tender_id`); Store s06 registers averaged $11.71 across 1,295 tender rows ($15,159.67 total).

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `Z-REPORT` | Terminal reconciliation record in `pos_s06_z_reports` (32 logged batches). | Yes |
| `CLOSED` | Completed register session in `register_sessions` matching a reconciliation entry. | Yes |
| `OPEN` | Active terminal session pending end-of-day count in `cash_drawer_counts`. | No |
| `COMPLIANT` | Verified opening/closing record within `sanitation_checks` (272 total network rows). | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist verification queries must reference `pos_s06_z_reports`, `sanitation_checks`, and `grinder_calibrations` directly.
- Store s06 generated exactly 32 Z-reports between 2026-08-01 and 2026-08-16 (2 per operational day); any day with fewer than 2 Z-reports indicates an unclosed register.
- As of 2026-08-17 15:30:00, closing checklists and evening register reconciliations for 2026-08-17 are not yet submitted.
- Raw ticket revenue ($14,262.60) does not match settled tender volume ($15,159.67) due to tip adjustments and drawer over/short entries.