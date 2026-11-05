# Store s05 Operational Checklist Reference

Operational procedures for Store s05 opening tasks, register settlement verification, and sanitation routines as of 2026-08-01 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Mandatory pre-trading routine verifying grinder calibration (20.0–35.0s extraction), refrigeration temperatures, and initial cash float. |
| Drawer Reconciliation | Matching physical count in `cash_drawer_counts` against calculated POS session totals in `register_reconciliations`. |
| Sanitation Check | Documented cleaning verification logged in `sanitation_checks` across defined prep and service stations. |
| Shift Assignment | Scheduled work allocation from `shift_assignments` matching predefined `shift_templates` (earliest 05:30, latest 13:00). |

## 2. Bespoke Metrics & Thresholds

- **Cash Variance** = `actual_amount` - `expected_amount` from `cash_drawer_counts`. Must equal $0.00; variances exceeding $\pm$5.00 require manager sign-off.
- **Grinder Calibration Threshold** = `grind_time_seconds` in `grinder_calibrations`. Must fall strictly between 20.0 and 35.0 seconds.
- **Refrigeration Temperature Threshold** = `temperature_celsius` in `temperature_readings`. Target between 1.0°C and 4.0°C; readings above 5.0°C require corrective logging.
- **Card Batch Variance** = SUM(`amount`) in `cardproc_transactions` - `batch_amount` in `cardproc_batches`. Must reconcile to 0 at closing.

## 3. Register & Entity Encodings

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `America/Los_Angeles` | Store operational timezone configured in `stores` and `sched_locations`. | N/A |
| `register_sessions` | Active terminal session; exactly 18 sessions across fleet on 2026-08-01. | Yes |
| `cash_drawer_counts` | Completed physical drawer counts; 18 records logged on 2026-08-01. | Yes |
| `register_reconciliations` | Final balanced register settlement; 18 records logged on 2026-08-01. | Yes |

## 4. Reporting Caveats

- Operating tasks in `store_tasks` and completions in `store_task_completions` currently reflect 0 rows; task validation relies directly on `sanitation_checks` (16 rows) and `temperature_readings` (64 rows).
- POS settlement requires pairing `cardproc_batches` (8 records, $4,000.00) with `card_settlements` (8 records, $161.71 in fees/adjustments).
- All operational logs are recorded under the `America/Los_Angeles` timezone.
- Drawer count records in `cash_drawer_counts` represent single-blind counts prior to generating manager z-reports.