# Store s07 Opening and Closing Checklist Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Routine | Store preparation tasks executed before opening, aligned with shift templates starting at 05:30. |
| Register Settlement | Balancing of drawer tenders and terminal totals via `cash_drawer_counts` and `register_reconciliations`. |
| Sanitation Check | Food safety and sanitization inspection logged under `sanitation_checks`. |
| Grinder Calibration | Grind size and dosing adjustment recorded under `grinder_calibrations`. |

## 2. Operational Metrics and Formulas

- **Drawer Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`; evaluated across 18 register drawer count events on 2026-08-01.
- **Card Settlement Capture** = SUM(`card_settlements.amount`); exactly 8 settlement records totaling $161.71 (average $20.21 per settlement batch).
- **Grinder Calibration Threshold** = `grinder_calibrations.calibration_value`; permitted operational setting bounds are 20.0 to 35.0 across 16 logged calibrations.
- **Receipt Void Ratio** = COUNT(`receipt_voids.id`) ÷ COUNT(`receipts.id`); tracks 16 void events across 793 store receipts ($7,389.32 gross revenue).

## 3. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 records; task verification must reference the 12 static definitions in `store_task_templates` alongside operational activity logs.
- Daily sanitation and climate audits on 2026-08-01 rely on 16 records in `sanitation_checks` and 64 entries in `temperature_readings`.
- Shift windows operate in `America/Los_Angeles` across 9 shift templates spanning 05:30 to 13:00.
- Register settlements for 2026-08-01 do not settle to the bank ledger same-day; the single posted `bank_transactions` entry ($6,058.16) cleared on 2026-08-02.