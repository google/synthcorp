# Store s02 Shift Handover Reference Note

Store s02 operational summary through 2026-08-06 15:30:00. Cumulative store register telemetry spans 617 tickets ($5,395.98), 1,297 ticket items ($5,560.75), 595 tenders ($5,720.53), and 15 closed Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active or completed terminal drawer session in `register_sessions` tied to `cash_drawer_counts` (108 chain-wide rows). |
| POS Tender | Processed payment record in `pos_s02_tenders` covering settled tickets (595 rows, averaging $9.61). |
| Z-Report | Final terminal balancing record stored in `pos_s02_z_reports` (15 rows across 2026-08-01 to 2026-08-05). |
| Shift Template | Predefined labor schedule window in `shift_templates` spanning start times from 05:30 to 13:00. |

## 2. Bespoke Metric Formulas

- **Average Ticket Value** = SUM(`ticket_amount`) ÷ COUNT(`ticket_id`), reading `pos_s02_tickets`; store s02 yields $8.75 across 617 records.
- **Average Item Price** = SUM(`item_amount`) ÷ COUNT(`item_id`), reading `pos_s02_ticket_items`; store s02 yields $4.29 across 1,297 records.
- **Drawer Tender Variance** = SUM(`amount`) in `pos_s02_tenders` ($5,720.53) minus SUM(`ticket_amount`) in `pos_s02_tickets` ($5,395.98).
- **Tip Pool Distribution** = SUM(`amount`) in `tip_pools` ($7,222.40 across 48 network rows) allocated across eligible shift hours.

## 3. Status Encodings

| Stored Value | Meaning | Counts in Reconciliation |
| --- | --- | --- |
| `OPEN` | Active register session accepting transactions; pending midday count. | No |
| `CLOSED` | Terminated session with completed `cash_drawer_counts` (108 records). | Yes |
| `RECONCILED` | Balanced drawer verified in `register_reconciliations` (108 records). | Yes |
| `SYNC_ERROR` | Terminal upload exception logged in `pos_sync_errors` (2 chain records). | No |

## 4. Reporting Caveats

- `pos_s02_z_reports` only contains data for 2026-08-01 through 2026-08-05; midday 2026-08-06 sessions remain unclosed.
- Network-wide sales reflect deductions from 90 rows in `receipt_voids` and 8 rows in `refunds` totaling $24.00.
- Staffing labor logs capture 360 rows in `shift_assignments`, 360 in `time_punches`, and 294 in `sched_time_clock`.