# Store s04 Shift Handover Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Terminal operational period in `register_sessions` tied to 1 of 18 `registers` and balanced via `cash_drawer_counts`. |
| Midday Handover | Midday operational transition recorded at 2026-08-01 15:30:00 reconciling morning shift activity. |
| Shift Parity | 1:1 scheduling balance across `shift_assignments` (70 rows), `time_punches` (70 rows), and `break_records` (70 rows). |
| Drawer Reconciliation | Final session audit matching cash and card counts in `register_reconciliations` (18 rows). |

## 2. Metric Formulas and Thresholds

- **Net Drawer Variance** = SUM(`cash_drawer_counts.closing_cash_amount`) − SUM(`cash_drawer_counts.expected_amount`); must evaluate to 0.00 across all 18 reconciliations.
- **Average Receipt Ticket** = SUM(`receipts.total_amount`) ÷ COUNT(`receipts.id`); portfolio benchmark is $9.32 across 793 receipts ($7,389.32 total amount).
- **Grinder Calibration Threshold** = `grinder_calibrations.calibration_value`; valid operational setting range is 20.0 to 35.0 across 16 logged calibrations.
- **Tip Pool Average Ticket** = SUM(`tip_pools.total_amount`) ÷ COUNT(`tip_pools.id`); target is $156.69 across 8 records ($1,253.49 total amount).

## 3. Reporting Caveats

- All transaction cancellations are recorded in `receipt_voids` (16 rows); `refunds` contains 0 rows, so post-settlement refund queries return zero.
- `receipt_payments` contains 761 rows ($7,854.30) against 793 `receipts` ($7,389.32); unpaid or single vs split-tender transactions account for the difference.
- Equipment compliance checks on 2026-08-01 require exactly 16 `sanitation_checks`, 64 `temperature_readings`, and 5 `waste_log` entries.
- Shift assignments adhere strictly to the 9 `shift_templates` spanning earliest start time 05:30 to latest template time 13:00.