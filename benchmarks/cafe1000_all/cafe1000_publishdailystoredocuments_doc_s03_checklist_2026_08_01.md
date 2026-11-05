# Store s03 Opening and Closing Checklist Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| `register_sessions` | Active POS drawer sessions; 18 sessions across 18 registers on 2026-08-01. |
| `cash_drawer_counts` | Opening and closing physical currency counts; 18 records logged. |
| `register_reconciliations` | End-of-day settlement balancing physical drawer cash against system totals; 18 records. |
| `sanitation_checks` | Food safety and sanitation checklist records; 16 logs recorded on 2026-08-01. |
| `grinder_calibrations` | Morning opening equipment calibration logs; 16 records ranging from 20.0 to 35.0. |

## 2. Operational Metrics

- **Register Settlement Variance** = `cash_drawer_counts.counted_amount` − `register_reconciliations.expected_amount`; flag any variance where value ≠ $0.00.
- **Card Settlement Batch Total** = SUM(`cardproc_batches.amount`); 8 batches recorded totaling $4,000.00 with an average ticket of $500.00.
- **Receipt Void Rate** = COUNT(`receipt_voids.void_id`) ÷ COUNT(`receipts.receipt_id`); 16 voids against 793 receipts ($7,389.32 gross revenue).
- **Sanitation Monitoring Coverage** = COUNT(`temperature_readings.reading_id`); exactly 64 cold storage and equipment logs recorded.

## 3. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; opening/closing checklist auditing relies on `sanitation_checks` (16 rows) and `grinder_calibrations` (16 rows).
- Opening shift template starts at 05:30 and afternoon changeover begins at 13:00 per `shift_templates` (9 templates across 70 shift assignments).
- Store operations observe `America/Los_Angeles` timezone across all 20 store locations; register sessions and reconciliations are dated 2026-08-01.
- No refunds were executed on 2026-08-01 (`refunds` contains 0 rows); total settlements derived from `receipt_payments` equal 761 transactions for $7,854.30.