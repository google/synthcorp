# Store s04 Shift Handover Reference

Operational handover reference for Store s04 as of 2026-08-13 15:30:00 (America/Los_Angeles). Historical baseline across 2026-08-01 through 2026-08-12 captures 1,048 tickets ($10,835.81 gross), 994 tenders ($11,419.71), 2,503 ticket items, and 24 Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Continuous terminal operation recorded in `register_sessions`, balanced per shift. |
| Midday Handover | Operational transfer between morning (starts 05:30) and afternoon (starts 13:00) shift templates. |
| Drawer Reconciliation | Variance check comparing counted tender in `cash_drawer_counts` against `register_reconciliations`. |
| Z-Report | Terminal closeout batch in `pos_s04_z_reports` finalizing drawer totals (2 runs per day). |

## 2. Bespoke Metrics & Thresholds

- **Drawer Cash Variance** = SUM(`actual_cash`) − SUM(`expected_cash`) from `cash_drawer_counts`; alert triggered if variance ≠ $0.00.
- **Midday Attach Rate** = COUNT(`item_id`) ÷ COUNT(`ticket_id`) using `pos_s04_ticket_items` and `pos_s04_tickets`; store s04 baseline is 2.39 (2,503 items / 1,048 tickets).
- **Average Ticket Value** = SUM(`gross_amount`) ÷ COUNT(`ticket_id`) from `pos_s04_tickets`; baseline target is $10.34.
- **Staffing Coverage** = COUNT(`time_punches`) ÷ COUNT(`shift_assignments`); must equal 1.00 at shift swap.

## 3. Register & Session Status Encodings

| Stored Value | Meaning | Counts in Handover |
| --- | --- | --- |
| `OPEN` | Session currently processing transactions | Yes |
| `CLOSED` | Session terminated and balanced with a completed Z-report | Yes |
| `RECONCILED` | Drawer count verified in `register_reconciliations` | Yes |
| `SUSPENDED` | Session temporarily locked during staff meal break | No |

## 4. Reporting Caveats

- Midday handover shifts align to `shift_templates` starting at 05:30 and 13:00.
- `pos_s04_z_reports` contains exactly 24 terminal batches across the 12 closed operating days (2 per day).
- Total tender value in `pos_s04_tenders` ($11,419.71) exceeds net ticket revenue ($10,835.81) due to recorded tips and tax.
- POS offline transactions or mismatch exceptions must be checked against `pos_sync_errors` (7 network incidents logged).