# Store s02 Shift Handover Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | POS terminal operational cycle in `register_sessions`; 18 sessions recorded on 2026-08-01. |
| Drawer Count | Cash audit record stored in `cash_drawer_counts`; balances against `register_reconciliations` (18 records). |
| Shift Assignment | Daily staff scheduling row in `shift_assignments`; 70 assignments aligned with 70 `time_punches`. |
| Tip Pool | Shift gratuity collection in `tip_pools`; 8 records totaling $1,253.49 ($156.69 average). |

## 2. Metric Formulas and Operational Thresholds

- **Average Receipt Ticket** = SUM(`receipts.gross_amount`) / COUNT(`receipts.id`); midday benchmark is $9.32 across 793 receipts ($7,389.32 gross revenue).
- **Payment Collection Variance** = SUM(`receipt_payments.gross_amount`) - SUM(`receipts.gross_amount`); network records $7,854.30 across 761 payments versus $7,389.32 across 793 receipts.
- **Punch Adherence Ratio** = COUNT(`time_punches.id`) / COUNT(`shift_assignments.id`); target is 1.00 (currently 70 punches across 70 assignments with 70 `break_records`).
- **Void Rate** = COUNT(`receipt_voids.id`) / COUNT(`receipts.id`); tracks cancellations prior to tender (16 voids recorded against 793 receipts).

## 3. Reporting Caveats

- Midday handover snapshot reflects operations as of 2026-08-01 15:30:00 for templates between 05:30 and 13:00 in timezone `America/Los_Angeles`.
- Exactly 18 `register_reconciliations` and 18 `cash_drawer_counts` match 18 `registers` and 18 `pos_terminal_configs`.
- Delivery channel dispatches count 96 events across 47 `dd_orders` ($400.00) and 49 `ue_orders` ($417.25), out of 215 total `online_orders`.
- Food safety and facility logs for 2026-08-01 comprise 16 `sanitation_checks`, 64 `temperature_readings`, and 5 `waste_log` entries.