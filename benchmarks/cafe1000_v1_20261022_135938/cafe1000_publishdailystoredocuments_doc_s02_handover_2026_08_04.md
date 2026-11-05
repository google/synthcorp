# Store s02 Shift Handover Reference Note

Store s02 operational handover as of 2026-08-04 15:30:00 (America/Los_Angeles). Records cover 2026-08-01 through 2026-08-04 with 372 store tickets ($3,253.04 gross, $8.74 average ticket), 785 ticket items ($3,360.50), and 360 tenders ($3,489.80).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active drawer assignment in `register_sessions` tied to `cash_drawer_counts` and `register_reconciliations`. |
| Midday Handover | Shift transition occurring between morning template (05:30) and afternoon shift template (13:00). |
| Z-Report | Final end-of-day register balancing report in `pos_s02_z_reports` (9 historical runs, 2026-08-01 to 2026-08-03). |
| Food Safety Log | Daily midday audit combining `sanitation_checks` and `temperature_readings` (3 summary rows on 2026-08-04). |

## 2. Bespoke Metrics & Thresholds

- **Ticket Item Average** = SUM(`pos_s02_ticket_items.amount`) ÷ COUNT(`pos_s02_ticket_items.item_id`); s02 baseline is $4.28 per item across 785 items.
- **Tender Variance** = SUM(`pos_s02_tenders.tender_amount`) − SUM(`pos_s02_tickets.total_amount`); totals $3,489.80 vs $3,253.04 ($236.76 variance due to tips and tax).
- **Grinder Calibration Threshold** = `grinder_calibrations.setting_value` must stay between 18.0 and 38.0 across all daily pulls.
- **Drawer Balancing Formula** = `register_reconciliations.closing_amount` − (`opening_amount` + `cash_sales_amount`); variance flag raised if |delta| > $0.00.

## 3. Status Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `OPEN` | Active drawer session in `register_sessions` during midday shift. | No |
| `RECONCILED` | Completed session in `register_reconciliations` matching drawer count. | Yes |
| `ERROR` | Hardware communication or transmission failure in `pos_sync_errors` (2 total errors). | No |
| `CALIBRATED` | Dial setting verified within acceptable grind size limits (18.0–38.0). | No |

## 4. Reporting Caveats

- Store s02 possesses 9 closed `pos_s02_z_reports` through 2026-08-03; 2026-08-04 midday reports remain open until end-of-day close.
- Network sync errors across registers (`pos_sync_errors` = 2) must be reconciled before finalizing shift tender summaries.
- Scheduled staffing utilizes 9 shift templates across 112 system employees; midday handovers overlap between 12:30 and 13:00.
- `sched_time_clock` punches (181 rows) and `sched_breaks` (181 rows) must match 1:1 before approving supervisor timecards.