# Store s01 Opening and Closing Checklist Reference

Operational checklist rules covering store s01 opening readiness, register settlement verification, and sanitation routines.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final register daily settlement export (`pos_s01_z_reports`), recording end-of-day register closure and totals. |
| Register Session | Active POS shift cycle logged in `register_sessions` (162 chain-wide rows, 2026-08-01 to 2026-08-09). |
| Drawer Count | Audit of physical cash in `cash_drawer_counts` verified against expected tender. |
| Dial-In | Morning espresso grinder calibration check logged in `grinder_calibrations`. |
| Sanitation Check | Food safety and surface cleaning verification logged in `sanitation_checks` (144 total records). |

## 2. Bespoke Metrics & Thresholds

- **Store s01 POS Ticket Volume**: Count of distinct `pos_s01_tickets` rows; exactly 1,069 records totaling $10,231.91 gross revenue (avg ticket $9.57).
- **Store s01 Tender Settlement**: SUM(`tender_amount`) from `pos_s01_tenders`; 1,036 transactions totaling $10,910.60.
- **Grinder Calibration Range**: `grinder_calibrations` calibration settings must fall between 17.0 and 38.0.
- **Cash Drawer Variance**: `actual_amount` − `expected_amount` in `int_cash_variances`; network variance across 18 audited records sits at $-1.00 (avg $-0.06).
- **Shift Opening Window**: Shift assignment start bounds mapped from `shift_templates` (05:30 earliest opening template to 13:00 closing shift).

## 3. Register & Settlement Encodings

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `pos_s01_z_reports` | EOD Z-report settlement records (24 rows, 2026-08-01 to 2026-08-08). | Yes |
| `card_settlements` | Batched card processing settlements (72 total records, $1,471.08). | Yes |
| `receipt_voids` | Voided transaction records (136 system rows). | No |
| `refunds` | Reversal transactions (16 system rows totaling $72.00). | No |

## 4. Reporting Caveats

- `store_task_templates` contains 12 checklist definitions, but `store_tasks` and `store_task_completions` currently contain 0 rows; task verification relies on log entries in `sanitation_checks`, `grinder_calibrations`, and `temperature_readings`.
- Store s01 daily Z-reports cover 2026-08-01 through 2026-08-08; simulation cutoff is 2026-08-09 15:30:00, so August 9 Z-reports are pending store close.
- Food safety log summaries for August 7 returned 0 rows in `view_food_safety_log_summary_2026_08_07`; fallback to raw `sanitation_checks` and `temperature_readings` (576 rows).