# Store s05 Shift Handover Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Operational shift change occurring at 13:00, succeeding the morning shift from 05:30 (`shift_templates`). |
| Register Session | Active POS till window tracked in `register_sessions` (72 system rows, 2026-08-01 through 2026-08-04). |
| Z-Report | Final register reconciliation report; store s05 generated 6 reports through 2026-08-03 (`pos_s05_z_reports`). |
| Cash Reconciliation | Drawer balancing entry recorded in `cash_drawer_counts` and validated in `register_reconciliations` (72 rows each). |

## 2. Operational Metrics & Formulas

- **Ticket Gross Total** = SUM(`amount`) from `pos_s05_tickets`; store s05 executed 261 tickets totaling $2,303.49 (average ticket $8.83).
- **Line Item Attachment** = COUNT(`item_id`) ÷ COUNT(`ticket_id`) using `pos_s05_ticket_items` and `pos_s05_tickets`; store s05 logged 559 items totaling $2,375.75 (average item $4.25).
- **Tender Settlement Total** = SUM(`amount`) from `pos_s05_tenders`; store s05 processed 249 tender transactions totaling $2,424.07 (average $9.74).
- **Grinder Calibration Range** = Setting reading in `grinder_calibrations`; must sit between 18.0 and 38.0 across all 64 recorded calibrations.

## 3. Reporting Caveats

- Store s05 Z-reports (`pos_s05_z_reports`) terminate on 2026-08-03 (6 records); 2026-08-04 midday numbers are unfinalized at the 15:30:00 simulation timestamp.
- Staffing attendance shows 240 records across `shift_assignments`, `time_punches`, and `break_records`, whereas schedule system tracking registers 181 entries in `sched_shifts`, `sched_time_clock`, and `sched_breaks`.
- All store records and timestamps operate under the America/Los_Angeles timezone.
- System-wide tables record 2 unresolved sync errors in `pos_sync_errors`; confirm terminal batch status across the 18 active terminals before auditing drawer differences.