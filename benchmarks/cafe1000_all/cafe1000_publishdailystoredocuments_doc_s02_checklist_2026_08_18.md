# Store s02 Opening and Closing Operational Reference

Operational execution records for store s02: 2,132 POS tickets ($22,475.18 gross), 2,049 tenders ($23,814.62), and 51 Z-reports covering 2026-08-01 through 2026-08-17.

## 1. Business Terminology

| Term | Definition |
| --- | --- |
| Dial-in | Morning espresso equipment calibration recorded in `grinder_calibrations`. |
| Z-Report | Final end-of-day register settlement record stored in `pos_s02_z_reports`. |
| Sanitation Check | Scheduled health routine recorded in `sanitation_checks` (288 network rows). |
| Cash Reconciliation | Balance verification between `cash_drawer_counts` and active `register_sessions`. |

## 2. Settlement and Audit Formulas

- **Drawer Variance** = `cash_drawer_counts.cash_amount` − `pos_s02_tenders.amount`. Evaluated via `int_cash_variances`; alert triggered if variance $\neq \$0.00$.
- **Register Settlement Rate** = COUNT(`pos_s02_z_reports`) ÷ COUNT(DISTINCT `register_sessions`). Store s02 logged 51 reports across 17 operating days (standard: 3 per day).
- **Dial-in Tolerance** = `grinder_calibrations.setting_value`. Opening checks must fall within 15.0 to 38.0.
- **Sanitation Routine Quota** = COUNT(`sanitation_checks`) per store day. Chain target requires 16 checks daily across 18 operating stores.

## 3. Status and Session Encodings

| Stored value | Meaning | Counts toward completion |
| --- | --- | --- |
| `ZREL` | Register session settled and Z-report released. 51 store s02 events. | Yes |
| `OPEN` | Register drawer active; opening checklist verified (shift window 05:30). | No |
| `COMPLETED` | Sanitation or maintenance checklist item finished and logged. | Yes |
| `PENDING` | Task scheduled but awaiting manager count verification. | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; opening/closing checklist auditing must query `sanitation_checks`, `grinder_calibrations`, and `pos_s02_z_reports` directly.
- Store s02 tender revenue ($23,814.62 across 2,049 rows) exceeds ticket revenue ($22,475.18 across 2,132 rows) due to card pre-authorizations and split payments.
- Shift assignments begin at 05:30; checklist actions timestamped before 05:30 associate with the previous operational day's close.
- Maintenance checklists for `water_filter_changes` (32 chain rows) only contain logged entries between 2026-08-07 and 2026-08-14.