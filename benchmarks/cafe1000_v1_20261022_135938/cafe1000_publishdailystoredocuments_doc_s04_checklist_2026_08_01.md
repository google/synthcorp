# Store s04 Opening and Closing Checklist Reference

Operational rules for Store s04 daily checklist completion, register settlement verification, and sanitation routines as of 2026-08-01.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | POS drawer shift assigned to a cashier, tracked in `register_sessions` (18 network rows on 2026-08-01). |
| Settlement Verification | Close-of-day register balancing matching `register_reconciliations` against `card_settlements` ($161.71 across 8 batches). |
| Sanitation Check | Food safety and surface disinfection audit recorded in `sanitation_checks` (16 total rows). |
| Calibration Check | Grinder dose/extraction validation stored in `grinder_calibrations` (target range 20.0 to 35.0). |

## 2. Bespoke Metrics & Thresholds

- **Cash Drawer Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`; flag if absolute variance > $0.00.
- **Register Settlement Discrepancy** = `register_reconciliations.total_counted` − `register_reconciliations.system_expected`; mandatory manager review if variance ≠ $0.00.
- **Grinder Calibration Threshold** = `grinder_calibrations.calibration_value`; compliant only when between 20.0 and 35.0 inclusive.
- **Refrigeration Temperature Compliance** = `temperature_readings.temperature_value`; evaluated across 64 scheduled daily readings.

## 3. Status Encodings

| Stored value | Meaning | Counts toward audit pass |
| --- | --- | --- |
| `COMPLETED` | Task verified and logged within scheduled shift | Yes |
| `PENDING` | Shift open or settlement currently in progress | No |
| `DISCREPANT` | Cash variance or temperature excursion logged | No |
| `FAILED` | Sanitation or calibration failed operational tolerance | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist reporting must query `sanitation_checks` (16 rows), `temperature_readings` (64 rows), and `cash_drawer_counts` (18 rows).
- Only 18 `register_sessions` and `register_reconciliations` exist across 20 total stores on 2026-08-01, reflecting two non-operational units.
- Opening checklists align to the 05:30 shift start and closing procedures execute through midday handoff at 13:00 per `shift_templates`.
- Credit settlement relies on `card_settlements` ($161.71 total), distinct from wholesale and web payment processor tables.