# Store s04 Opening and Closing Checklist Reference

Operational checklist rules for Store s04 covering daily opening procedures, register reconciliations, and closing sanitation as of 2026-08-19 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| `pos_s04_z_reports` | End-of-day register settlement printouts; 36 records between 2026-08-01 and 2026-08-18. |
| `cash_drawer_counts` | Opening float and closing cash balance entries; 342 rows network-wide across 18 registers. |
| `grinder_calibrations` | Opening espresso dial-in adjustments; setting values range from 15.0 to 38.0 across 306 logs. |
| `sanitation_checks` | Periodic facility and food safety checklists; 304 records logged chain-wide. |

## 2. Bespoke Metrics & Thresholds

- **Register Cash Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`. Chain-wide variance tracked in `int_cash_variances` totals -$23.00 across 198 records (mean -$0.12).
- **Settlement Verification Ratio** = SUM(`pos_s04_tenders.amount`) ÷ SUM(`pos_s04_z_reports.gross_amount`). Store s04 logged $17,127.43 across 1,437 tender events matching 36 Z-reports.
- **Average Ticket Value** = SUM(`pos_s04_tickets.amount`) ÷ COUNT(`pos_s04_tickets.ticket_id`). Store s04 baseline is $10.78 per ticket ($16,227.48 total across 1,506 tickets).
- **Espresso Dial-In Range** = `grinder_calibrations.setting_value`. Must verify calibration strictly within [15.0, 38.0] during morning setup.

## 3. Reporting Caveats

- `store_tasks` and `store_task_completions` currently contain 0 rows; checklist audit queries must join directly to `pos_s04_z_reports`, `cash_drawer_counts`, and `sanitation_checks`.
- Store s04 operates in `America/Los_Angeles`; opening shift templates begin at 05:30 and closing shifts terminate after 13:00.
- As of simulation timestamp 2026-08-19 15:30:00, Z-reports for 2026-08-19 remain unclosed; Z-report history ends on 2026-08-18.
- Store ticket counts (1,506) exceed processed tenders (1,437) due to non-tendered voids and transaction timing.