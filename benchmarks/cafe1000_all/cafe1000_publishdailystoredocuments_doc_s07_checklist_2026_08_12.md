# Store s07 Opening & Closing Checklist Reference

Operational checklist covering opening routines, register settlements, and sanitation tracking across store `s07`.

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register closure report stored in `pos_s07_z_reports` (`pos_z_reports`). |
| Register Session | POS terminal operational shift in `register_sessions` tied to `cash_drawer_counts`. |
| Sanitation Check | Routine food safety & cleanliness inspection recorded in `sanitation_checks` (192 network rows). |
| Register Reconciliation | End-of-day cash/tender audit recorded in `register_reconciliations` (216 rows). |

## Bespoke Formulas & Thresholds

- **Store s07 Net POS Ticket Revenue**: SUM(`pos_s07_tickets.ticket_net_amount`) = $9,474.91 across 933 tickets (average ticket $10.16).
- **POS Tender Variance**: SUM(`pos_s07_tenders.amount`) − SUM(`pos_s07_tickets.ticket_net_amount`) = $10,148.12 − $9,474.91 = +$673.21 across 904 tender rows.
- **Grinder Dial-In Calibration Range**: `grinder_calibrations.setting` must remain strictly between 16.0 and 38.0 across all daily opening routines (194 logs).
- **Scheduled Opening Shift Template**: Opening baristas run on `shift_templates` starting at 05:30; closing templates conclude up to 13:00.

## Task Status & Checklist Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `pos_s07_z_reports` | EOD closed register batch (22 reports for store s07, 187 system-wide). | Yes |
| `pos_sync_errors` | Unresolved POS transaction sync issues (5 total network rows). | No |
| `incident_reports` | Unplanned operational checklist exceptions or store incidents (25 network records). | No |
| `water_filter_changes` | Preventive water filtration maintenance event logged on 2026-08-07 (16 total rows). | Yes |

## Reporting Caveats

- `store_tasks`, `store_task_completions`, and `store_task_templates` contain 0 runtime task execution rows; sanitation checklist audits must query `sanitation_checks` and `temperature_readings` (768 records).
- POS reporting for `s07` covers 2026-08-01 through 2026-08-11 across 22 Z-reports; simulation operational timestamp is 2026-08-12 15:30:00.
- Cash variance in `int_cash_variances` across all stores reports a total net variance of -$19.00 across 72 reconciliation records (avg -$0.26 per count).
- Store s07 logged 2,198 item sales (`pos_s07_ticket_items`) totalling $9,754.35 (average $4.44/item).