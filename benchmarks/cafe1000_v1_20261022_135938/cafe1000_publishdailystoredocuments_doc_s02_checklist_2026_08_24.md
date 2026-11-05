# Store s02 Opening and Closing Checklist Reference

Operational checklist controls for store s02 spanning register settlement, temperature logs, and sanitation routines (2026-08-01 to 2026-08-24).

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register settlement record in `pos_s02_z_reports` (69 batches, 2026-08-01 to 2026-08-23). |
| Drawer Reconciliation | Verification comparing physical drawer totals in `cash_drawer_counts` against `register_reconciliations` (432 network rows). |
| Sanitation Check | Food-contact surface and routine wash logs tracked in `sanitation_checks` (384 system rows). |
| Opening Temp Log | Cold-holding and unit readings recorded in `temperature_readings` (1,537 system rows) before shift start. |

## Operational Formulas and Thresholds

- **Cash Variance** = `cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`. System-wide variance totals -$37.00 across 288 records in `int_cash_variances`.
- **Store s02 Tender Capture Rate** = `pos_s02_tenders.amount` ($35,205.12 across 2,848 rows) ÷ `pos_s02_tickets.amount` ($33,186.34 across 2,953 rows).
- **Item Density** = `pos_s02_ticket_items` (7,547 rows) ÷ `pos_s02_tickets` (2,953 rows), running at 2.56 items per ticket ($4.54 average line amount).
- **Shift Template Punctuality** = Earliest shift open starts at 05:30 based on `shift_templates` (9 templates defined, closing at 13:00).

## Status Encodings

| Stored value | Meaning | Settled in Daily Z-Report |
| --- | --- | --- |
| `CLOSED` | Shift ended, drawer counted, and terminal session closed. | Yes |
| `BALANCED` | Register cash count exactly matches expected settlement balance. | Yes |
| `FLAGGED` | Discrepancy logged between actual tender and drawer count. | No |
| `COMPLETED` | Operational checklist routine verified and recorded in checklist log. | Yes |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task adherence must be derived from `sanitation_checks` (384 rows), `temperature_readings` (1,537 rows), and `store_task_templates` (12 rows).
- `pos_s02_z_reports` spans 2026-08-01 through 2026-08-23 (69 rows), whereas `cash_drawer_counts` and `register_reconciliations` include entries through 2026-08-24.
- All store s02 operating hours, shift assignments, and settlement timestamps evaluate under the `America/Los_Angeles` timezone per `dim_store` and `stores`.