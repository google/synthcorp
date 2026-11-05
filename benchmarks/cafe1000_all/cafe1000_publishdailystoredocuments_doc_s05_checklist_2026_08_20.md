# Store s05 Opening & Closing Operational Reference

Operational logging across 2026-08-01 through 2026-08-20 for Store s05. POS register telemetry records 1,614 tickets ($17,334.90), 3,941 line items ($17,804.75), 1,561 tenders ($18,376.17), and 38 Z-reports.

## Terminology

| Term | Definition |
| --- | --- |
| Shift Open | Verification of register starting drawer floats in `bb_tbl_drawer` and calibration checks. |
| Z-Report | Final end-of-day register settlement generated in `pos_s05_z_reports` / `pos_z_reports`. |
| Dial-In Wastage | Espresso beans purged during grinder calibration before service recorded in `waste_log`. |
| Sanitation Cycle | Scheduled surface and equipment line sanitations logged in `sanitation_checks`. |

## Bespoke Metrics & Thresholds

- **Grinder Calibration Dial-In**: Stored target setting in `grinder_calibrations` must sit between 15.0 and 38.0.
- **Register Settlement Variance**: Evaluated as `int_cash_variances` (recorded system-wide at $-26.00 across 216 records, averaging $-0.12). Zero tolerance for unlogged discrepancies.
- **Store s05 Average Ticket**: $10.74 per ticket (`pos_s05_tickets`), with an average item gross of $4.52 (`pos_s05_ticket_items`).
- **Store s05 Tender Realization**: $11.77 per tender across 1,561 transactions (`pos_s05_tenders`).

## Task Status & Entity Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `America/Los_Angeles` | Local store operating timezone for `stores` / `dim_store`. | Yes |
| `pos_s05_z_reports` | Verified daily register closeout report (38 records logged). | Yes |
| `sanitation_checks` | Store sanitation log (320 records across all store locations). | Yes |
| `water_filter_changes` | Preventive water filtration servicing (32 total chain records). | Yes |

## Reporting Caveats

- Operating tasks and operational records in `store_tasks`, `store_task_completions`, and `fct_store_tasks` contain 0 rows; task verification relies on physical logs, `pos_s05_z_reports`, and `sanitation_checks`.
- Store s05 POS raw extract spans 2026-08-01 to 2026-08-19; operations on 2026-08-20 reflect active simulation mid-day state (15:30:00).
- Register cash drawer audits run concurrently via `bb_tbl_drawer_count` (144 chain counts totaling $81,600.00).
- `temperature_readings` (1,281 chain rows) must be joined with equipment records to isolate s05 refrigeration checks.