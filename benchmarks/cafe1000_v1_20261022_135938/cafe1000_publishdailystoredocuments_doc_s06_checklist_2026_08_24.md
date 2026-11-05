# Store s06 Checklist & Settlement Verification

Operational checklist and register closeout reference for Store s06 (timezone `America/Los_Angeles`).

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Terminal closeout batch in `pos_s06_z_reports` (46 rows, 2026-08-01 to 2026-08-23). |
| Opening Dial-in | Equipment calibration logged in `grinder_calibrations` (range 15.0 to 38.0 seconds). |
| Drawer Reconciliation | Matching drawer currency to register session totals in `register_reconciliations`. |
| Sanitation Routine | Health checks captured in `sanitation_checks` (384 operational records). |

## Operational Metrics

- **Register Cash Variance** = `actual_amount` − `expected_amount` from `register_reconciliations`; tracks drawer discrepancies via `int_cash_variances` ($-37.00 across 288 records).
- **Tender Settlement Ratio** = SUM(`pos_s06_tenders.amount`) ÷ SUM(`pos_s06_tickets.amount`); store s06 generated $23,624.89 tenders across 1,871 records versus $22,151.05 ticket total across 1,934 records.
- **Grinder Calibration Threshold** = `calibration_value` in `grinder_calibrations`; must test between 15.0 and 38.0 seconds during morning opening dial-in.
- **Opening Shift Window** = Earliest shift template start time of 05:30 against latest closeout templates ending after 13:00 in `shift_templates`.

## Status Encodings

| Stored value | Meaning | Reconciled / Valid |
| --- | --- | --- |
| `CLOSED` | Register session closed with Z-report verified in `pos_s06_z_reports`. | Yes |
| `OPEN` | Active, unverified register session in `register_sessions`. | No |
| `PASS` | Sanitation or equipment check meeting threshold in `sanitation_checks`. | Yes |
| `FAIL` | Out-of-tolerance check requiring remediation before opening. | No |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task verification relies directly on telemetry from `sanitation_checks`, `grinder_calibrations`, and `pos_s06_z_reports`.
- Store s06 has exactly 46 `pos_s06_z_reports` rows spanning 2026-08-01 through 2026-08-23, representing 2 terminal runs per day.
- Credit card totals settle independently via processor files in `card_settlements` (192 records network-wide) rather than local POS batches.
- Bi-weekly preventative sanitation via `water_filter_changes` is bounded between 2026-08-07 and 2026-08-21 (48 rows total).