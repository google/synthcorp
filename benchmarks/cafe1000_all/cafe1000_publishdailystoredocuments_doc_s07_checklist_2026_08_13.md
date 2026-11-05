# Store s07 Opening and Closing Checklist Operational Reference

Operational logging reference for Store s07 checklist execution, drawer settlements, and daily food safety compliance. Operational window covers 2026-08-01 through 2026-08-13 across 20 system stores.

## 1. Terminology

| Term | Definition |
| --- | --- |
| POS Shift Batch | Registered session lifecycle tracked in `pos_s07_z_reports` and `register_sessions`. |
| Settlement Reconciliation | End-of-day register balancing matching `cash_drawer_counts` against `register_reconciliations`. |
| Sanitation Check | Food safety and routine inspection entries recorded in `sanitation_checks` and `view_food_safety_log_summary_YYYY_MM_DD`. |
| Shift Window | Morning opening shift starting at 05:30 through closing handover at 13:00 per `shift_templates`. |

## 2. Bespoke Metrics & Thresholds

- **Store s07 Net Ticket Sales**: SUM(`gross_amount`) from `pos_s07_tickets` ($10,354.34 across 1,012 tickets; average ticket $10.23).
- **POS Drawer Variance**: SUM(`variance_amount`) from `int_cash_variances` across 90 register events (aggregate net variance -$11.00; average -$0.12).
- **Grinder Calibration Range**: Acceptable dial-in setting threshold between 16.0 and 38.0 logged in `grinder_calibrations` (210 total system logs).
- **Settled Card Processing Batch**: SUM(`batch_amount`) in `cardproc_batches` totaling $104,343.71 across 104 batch records (average $1,003.30).

## 3. Status Encodings

| Stored value | Meaning | Included in Checklist Completion |
| --- | --- | --- |
| `pos_s07_z_reports` | End-of-day register close verified (24 rows for store s07). | Yes |
| `sanitation_checks` | Store sanitation protocol executed (208 network records). | Yes |
| `water_filter_changes` | Preventive maintenance routine performed (16 events logged on 2026-08-07). | Yes |
| `receipt_voids` | Cancelled pre-tender transaction line (195 rows across chain). | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist verification relies directly on `sanitation_checks` (208 rows) and `pos_s07_z_reports` (24 rows).
- POS tender reconciliation in `pos_s07_tenders` contains 981 transactions totaling $11,082.59 against 1,012 tickets in `pos_s07_tickets`.
- Temperature monitoring in `temperature_readings` has 832 logs, but zero entries post to `temperature_excursions` or `corrective_actions`.
- System food safety flash view logged 0 checks on 2026-08-07 and 2026-08-13 (`view_food_safety_log_summary_2026_08_07`, `view_food_safety_log_summary_2026_08_13`).