# Store s03 Operational Checklist & Register Settlement Reference

Operating records for store `s03` covering opening routines, register reconciliation, and sanitation procedures through simulation timestamp 2026-08-12 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Mandatory verification of POS configuration (`pos_terminal_configs`), grinder calibration, and initial cash float before shift start. |
| Z-Report | Final end-of-day register closure report (`pos_s03_z_reports` / `pos_z_reports`) summarizing gross receipts and tender breakdown. |
| Cash Drawer Count | Mid-day or closing physical drawer audit logged in `cash_drawer_counts` and compared against expected sales. |
| Sanitation Check | Food safety and surface hygiene verification logged in `sanitation_checks` (192 network rows). |

## Bespoke Metrics & Thresholds

- **Register Cash Variance** = physical count (`cash_drawer_counts.counted_amount`) − expected drawer cash (`register_reconciliations.expected_amount`). Threshold: flag when ABS variance > $0.00 (`int_cash_variances` across network tracks 72 rows, total $-19.00).
- **Store s03 Average Ticket** = `SUM(pos_s03_tickets.gross_amount)` ÷ `COUNT(pos_s03_tickets.id)`. Ground truth for store s03: $9,141.26 ÷ 892 tickets = $10.25 (vs. tenders total $9,678.25 across 855 records, average $11.32).
- **Grinder Calibration Drift** = Dial-in setting recorded in `grinder_calibrations`. Permissible range spans 16.0 to 38.0.
- **Dial-in Wastage Daily** = Tracked in `rpt_dial_in_wastage_daily` (32 rows); requires re-calibration when beans consumed exceed scheduled morning allowance.

## Encodings & Reconciliation Statuses

| Stored Value | Meaning | Counts as Valid Settlement |
| --- | --- | --- |
| `pos_s03_z_reports` | EOD register settlement finalized (22 rows for store s03, 2026-08-01 to 2026-08-11). | Yes |
| `pos_sync_errors` | Unsynchronized terminal transaction batches (5 network rows). | No |
| `receipt_voids` | Register voids prior to tender completion (181 network rows). | No |
| `refunds` | Processed customer register reversals (24 network rows, gross $104.00). | No |

## Reporting Caveats

- Store `s03` POS terminal tables (`pos_s03_tickets`, `pos_s03_tenders`, `pos_s03_z_reports`) cover 2026-08-01 through 2026-08-11; checklist activity on 2026-08-12 remains open.
- Network `store_tasks`, `store_task_completions`, and `store_task_templates` (12 templates) contain 0 logged completion rows; audit checklists via `sanitation_checks` and `register_reconciliations`.
- Water filter changes are logged on a discrete cycle (16 records on 2026-08-07); verify equipment ID in `equipment` before signing off monthly plumbing tasks.
- Shift assignments operate from `shift_templates` starting at 05:30 (earliest opening) to 13:00 (closing handoff).