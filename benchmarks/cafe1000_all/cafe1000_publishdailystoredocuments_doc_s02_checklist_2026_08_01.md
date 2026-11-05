# Store s02 Opening and Closing Checklist Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Pre-trade routine verifying equipment calibration and initial drawer baseline prior to 05:30 shift templates. |
| Register Settlement | Shift verification matching physical cash counts against recorded POS receipts and card processor batches. |
| Sanitation Check | Food safety inspection logging equipment surface sanitization and storage temperature status. |
| Grinder Calibration | Espresso burr calibration verifying extraction runtime within the standard 20.0 to 35.0 seconds window. |

## 2. Bespoke Metrics & Thresholds

- **Cash Drawer Variance** = `cash_drawer_counts.counted_cash` − `cash_drawer_counts.system_expected_cash`; flagged if absolute difference > $0.00 across 18 drawer counts.
- **Grinder Calibration Threshold** = `grinder_calibrations.shot_time_seconds`; valid operational window is 20.0 to 35.0 seconds.
- **Card Batch Balance** = SUM(`cardproc_batches.amount`) − SUM(`card_settlements.amount`); expected difference of $0.00 across 8 card processor batches totaling $4,000.00.
- **Cold Storage Compliance** = `temperature_readings.temp_f`; evaluated across 64 logs on 2026-08-01 with 0 excursion alerts.

## 3. Status Encodings

| Stored value | Meaning | Counts as settled |
| --- | --- | --- |
| `COMPLETED` | Routine executed and signed off by shift lead. | Yes |
| `PENDING` | Routine active or scheduled for end-of-day trade. | No |
| `EXCURSION` | Threshold breached (out-of-range temperature or calibration). | No |
| `RECONCILED` | Register drawer session balanced against closed tenders. | Yes |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task auditing queries must derive status directly from `sanitation_checks` (16 rows) and `register_reconciliations` (18 rows).
- No return tickets exist in `refunds` (0 rows); daily adjustments are tracked strictly via `receipt_voids` (16 rows).
- Current database snapshot is bounded at simulation timestamp 2026-08-01 15:30:00 (America/Los_Angeles); evening closing settlements remain open.
- Register payments cover 18 register sessions with 761 receipt payments ($7,854.30 total) reconciled against card processor batches.