# Store s03 Opening and Closing Checklist Reference

Operational checklist execution and settlement tracking for Store s03 across the August 2026 reporting window (2026-08-01 to 2026-08-20 15:30:00).

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final register settlement audit row in `pos_s03_z_reports`; Store s03 has 38 completed runs. |
| Drawer Count | Cash drawer audit captured in `cash_drawer_counts` and paired with `register_reconciliations`. |
| Sanitation Check | Food safety and hygiene log stored in `sanitation_checks` (320 total records through 2026-08-20). |
| Task Template | Operational checklist definition configured in `store_task_templates` (12 active templates). |

## Bespoke Metrics & Thresholds

- **Settlement Variance** = SUM(`actual_amount`) − SUM(`expected_amount`) from `int_cash_variances`; network logged 216 records totaling -$26.00 (average -$0.12).
- **Z-Report Revenue Realization** = SUM(`tender_total`) from `pos_s03_tenders`; Store s03 logged 1,491 tenders totaling $17,647.81 across 38 Z-reports.
- **Store Ticket Average** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s03_tickets`; Store s03 baseline is $10.74 across 1,545 tickets ($16,597.08).
- **Food Safety Temp Threshold** = Temperature readings evaluated in `temperature_readings` (1,281 readings); 0 logged temperature excursions.

## Task & Shift Encodings

| Stored value | Meaning | Checklist state |
| --- | --- | --- |
| `05:30` | Earliest opening shift template start time in `shift_templates`. | Active Opening |
| `13:00` | Latest mid/closing shift template start time in `shift_templates`. | Active Closing |
| `Z_REPORT` | End-of-day register settlement record in `pos_s03_z_reports` (38 rows). | Settled |
| `TEMPLATE_DEF` | Checklist configuration in `store_task_templates` (12 rows). | Configured |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task compliance must be derived from proxy tables (`sanitation_checks`, `pos_s03_z_reports`, and `cash_drawer_counts`).
- Store s03 Z-reports cover 2026-08-01 through 2026-08-19 (38 runs); the simulation date of 2026-08-20 15:30:00 has not posted end-of-day Z-settlements.
- Ticket records (`pos_s03_tickets`: 1,545 rows, $16,597.08) do not align 1:1 with tenders (`pos_s03_tenders`: 1,491 rows, $17,647.81) due to multi-tender transactions and discount line offsets.
- Register reconciliation covers 360 sessions network-wide; filter strictly on Store s03 register terminal IDs from `registers` (18 total network units).