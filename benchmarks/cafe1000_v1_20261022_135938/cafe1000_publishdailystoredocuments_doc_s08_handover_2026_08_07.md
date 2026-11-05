# Store s08 Shift Handover Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| Handover Session | Midday operational transition recorded at simulation timestamp 2026-08-07 15:30:00. |
| Register Session | Terminal shift cycle tracked in `register_sessions` (126 network-wide rows). |
| Z-Report | POS closeout balance report stored in `pos_s08_z_reports` (12 store records). |
| Midday Coverage | Shift block defined between `shift_templates` opening (05:30) and relief (13:00). |

## Metric Formulas & Thresholds

- **Gross POS Revenue** = SUM(`amount`) FROM `pos_s08_tickets`; s08 baseline is $4,602.94 across 517 tickets (mean ticket $8.90).
- **Tender Balance** = SUM(`amount`) FROM `pos_s08_tenders`; s08 tender total is $4,863.35 across 497 payment events.
- **Items Per Ticket** = COUNT(`item_id`) ÷ COUNT(DISTINCT `ticket_id`); s08 ratio is 2.14 items/ticket (1,109 `pos_s08_ticket_items` totaling $4,757.75).
- **Drawer Discrepancy** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount` in `register_reconciliations`; operational tolerance threshold is exactly $0.00.

## Register & Shift Status Encodings

| Stored value | Meaning | Counts toward active session |
| --- | --- | --- |
| `OPEN` | Active register session currently accepting customer tickets. | Yes |
| `CLOSED` | Shift completed and terminal locked for reconciliation. | No |
| `RECONCILED` | Drawer count verified against `pos_s08_z_reports`. | No |
| `SYNC_ERROR` | Offline terminal buffer holding unsynced export batches. | No |

## Reporting Caveats

- Store s08 Z-reports (`pos_s08_z_reports`) cover 2026-08-01 through 2026-08-06 (12 rows); 2026-08-07 midday reports remain open until final closing.
- System-wide sync errors (`pos_sync_errors`) hold 2 unresolved events; verify local buffer flush before approving drawer count.
- Shift staffing compliance requires 1:1 validation between `shift_assignments` (417 rows), `time_punches` (417 rows), and `break_records` (417 rows).
- Midday food safety checklist (`view_food_safety_log_summary_2026_08_07`) records 0 completed entries as of 15:30:00.