# Store s01 Opening and Closing Checklist Operational Reference

Operational baseline for Store s01 covering opening procedures, register settlement verification, and sanitation logs for 2026-08-01 through 2026-08-17.

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | POS end-of-day register settlement generated in `pos_s01_z_reports` (48 records). |
| Cash Drawer Count | Cash audit recorded in `cash_drawer_counts` (306 network rows) at shift open and close. |
| Register Reconciliation | Balancing of payment totals against counts in `register_reconciliations` (306 rows). |
| Sanitation Check | Food safety and cleaning verification logged in `sanitation_checks` (272 network rows). |

## Metrics and Thresholds

- **Settlement Variance** = `cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`; discrepancy threshold is $0.00.
- **Store s01 Average Ticket** = SUM(`pos_s01_tickets.amount`) ÷ COUNT(`ticket_id`); baseline is $10.61 ($21,870.57 gross across 2,062 tickets).
- **Store s01 Average Tender** = SUM(`pos_s01_tenders.amount`) ÷ COUNT(`tender_id`); baseline is $11.66 ($23,305.75 gross across 1,999 tenders).
- **Daily Terminal Close Rate** = COUNT(`pos_s01_z_reports.report_id`) ÷ operating days; standard is 3.0 closes/day (48 reports over 16 active days).

## Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `CLOSED` | Register session reconciled and ended with an operational Z-report. | Yes |
| `OPEN` | Active morning register session initiated from `register_sessions`. | No |
| `PASS` | Sanitation inspection or temperature reading verified within bounds. | N/A |
| `FAIL` | Sub-standard inspection requiring immediate corrective cleaning. | N/A |

## Reporting Caveats

- Tables `store_tasks` and `store_task_completions` contain 0 rows; task compliance cannot be queried there and must be inferred from `pos_s01_z_reports` and `sanitation_checks`.
- Store s01 opening shift assignments strictly follow `shift_templates` beginning at 05:30 (America/Los_Angeles).
- Operational records for `pos_s01_z_reports` span 2026-08-01 through 2026-08-16; 2026-08-17 closing reports had not posted as of 15:30:00 simulation time.
- Aggregated mart table `ops_mart_task_compliance` has 0 rows; analyze raw logs in `sanitation_checks` and `temperature_readings` (1,088 rows).