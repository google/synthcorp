# Store s03 Opening and Closing Checklist Reference

Operational checklist and settlement verification for Store s03 across the 2026-08-01 to 2026-08-15 POS audit window (simulation timestamp: 2026-08-16 15:30:00).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register settlement export (`pos_s03_z_reports`, 30 total rows). |
| Drawer Count | Cash drawer tally captured per shift session (`cash_drawer_counts`, 288 network rows). |
| Sanitation Check | Food safety and sanitation routine audit log (`sanitation_checks`, 256 network rows). |
| Reconciliation | Comparison of cash drawer counts against recorded tenders (`register_reconciliations`, 288 network rows). |

## 2. Metric Formulas

- **Store Ticket Average** = SUM(`gross_amount`) ÷ COUNT(`pos_s03_tickets`); Store s03 generated $12,750.85 across 1,206 tickets ($10.57 average).
- **Tender Gross Total** = SUM(`amount`) from `pos_s03_tenders`; Store s03 recorded $13,550.93 across 1,160 tender transactions ($11.68 average).
- **Item Sales Revenue** = SUM(`gross_amount`) from `pos_s03_ticket_items`; Store s03 totaled $13,142.75 across 2,940 items ($4.47 average).
- **Cash Variance** = `actual_cash_amount` − `expected_cash_amount` from `int_cash_variances` (144 records network-wide totaling -$6.00, averaging -$0.04).

## 3. Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `ZREL` | Register session settled and released to ledger. | Yes |
| `CLOSED` | Register session completed and drawer reconciled without critical variance. | Yes |
| `OPEN` | Active register session or shift; tasks and counts pending. | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task compliance is inferred via `sanitation_checks` (256 rows) and `register_reconciliations` (288 rows).
- POS export tables (`pos_s03_tickets`, `pos_s03_z_reports`) cover 2026-08-01 to 2026-08-15, while central `register_sessions` run through 2026-08-16.
- Operating schedules cannot join to `store_hours`, `store_openings`, or `store_closures` (all 0 rows); shifts follow `shift_templates` (earliest 05:30, latest 13:00).
- All store operational timestamps are normalized under `America/Los_Angeles`.