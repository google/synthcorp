# Store s01 Shift Handover Reference

Simulation cutoff: 2026-08-18 15:30:00. Operational window: 2026-08-01 to 2026-08-18.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Terminal shift cycle in `register_sessions` (324 system rows, 18 registers). |
| Z-Report | End-of-day or shift register settlement in `pos_s01_z_reports` (51 runs for s01). |
| Midday Handover | Shift transition occurring between morning (05:30) and afternoon (13:00) templates. |
| Drawer Reconciliation | Matching physical count in `cash_drawer_counts` to `register_reconciliations` (324 records). |

## Bespoke Metric Formulas and Thresholds

- **Average Ticket** = SUM(`pos_s01_tickets.total_amount`) / COUNT(`pos_s01_tickets.ticket_id`). Store s01 baseline: $10.72 across 2,199 tickets ($23,576.02 total).
- **Tender-Ticket Delta** = SUM(`pos_s01_tenders.amount`) - SUM(`pos_s01_tickets.total_amount`). s01 historical delta: $25,122.76 tenders (2,133 records) vs $23,576.02 tickets.
- **Cash Variance** = SUM(`cash_drawer_counts.actual_amount`) - SUM(`cash_drawer_counts.expected_amount`). System-wide net variance is -$21.00 across 180 records in `int_cash_variances` (average -$0.12).
- **Staffing Coverage** = COUNT(`time_punches.punch_id`) / COUNT(`shift_assignments.assignment_id`). Scheduled coverage evaluates against 1,107 shift assignments, 1,107 time punches, and 1,107 break records.

## Status Encodings

| Stored Value | Meaning | Counts Toward Handover |
| --- | --- | --- |
| `ACTIVE_L2` | Active open terminal session during midday operations. | Yes |
| `ZREL` | Register released, drawer counted, and reconciled to Z-report. | Yes |
| `OPEN` | Shift punch active without clock-out in `time_punches`. | No |
| `SYNC_ERR` | POS sync failure; 8 records recorded in `pos_sync_errors`. | No |

## Reporting Caveats

- `pos_s01_tickets` contains 2,199 finalized tickets through 2026-08-17; live midday transactions for 2026-08-18 post-12:00 remain in raw POS buffers prior to batch ingestion.
- Store s01 logged 51 `pos_s01_z_reports` across 17 closed days, reflecting an average of exactly 3 drawer closures per operational day.
- Tip allocations reconcile via `tip_pools` (144 records system-wide, $23,476.63) and must not be factored into `pos_s01_tenders` drawer balancing.
- Grinder settings must stay within calibrated operational bounds (15.0 to 38.0) across all 290 calibration logs before handing over counter equipment.