# Store s04 Opening and Closing Checklist Operational Reference

Operational log data for store s04 across 2026-08-01 to 2026-08-12 (simulation cutoff 2026-08-13 15:30:00, timezone `America/Los_Angeles`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning prep procedures beginning at 05:30 per `shift_templates`. |
| Z-Report | Final end-of-day register settlement record (`pos_s04_z_reports`, 24 rows). |
| Cash Variance | Discrepancy between counted drawer cash and logged tenders (`int_cash_variances`). |
| Sanitation Check | Food safety and surface cleaning logs (`sanitation_checks`, 208 rows network-wide). |

## 2. Metrics and Formulas

- **Register Cash Variance** = `cash_drawer_counts.amount` − `pos_s04_tenders.amount`. Network-wide variance sums to -$11.00 across 90 records in `int_cash_variances` (average -$0.12).
- **Store s04 Tender Coverage** = SUM(`pos_s04_tenders.amount`) ÷ SUM(`pos_s04_tickets.total_amount`). Store s04 logged $11,419.71 across 994 tenders against $10,835.81 across 1,048 tickets.
- **Sanitation Log Compliance** = COUNT(`sanitation_checks.check_id`) per store day. Requires morning opening and evening closing entries; 208 entries exist across 20 stores.

## 3. Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `CLOSED` | Shift complete with finalized reconciliation and generated Z-report. | Yes |
| `OPEN` | Register drawer currently active; awaiting end-of-day reconciliation. | No |
| `ZREL` | Reconciled loyalty member status flag applied during daily settlement. | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows despite 12 `store_task_templates`; audits must verify completions via `register_reconciliations` (234 rows) and `sanitation_checks`.
- `pos_s04_z_reports` contains exactly 24 records spanning 2026-08-01 through 2026-08-12; August 13 settlement data remains open as of 15:30:00.
- Timestamps for opening shifts (05:30) and closing Z-reports are recorded in `America/Los_Angeles` local time.
- Line-item voids (40 records in `int_voids_and_comps`) do not post to `pos_s04_tenders` and must be excluded from gross cash drawer totals.