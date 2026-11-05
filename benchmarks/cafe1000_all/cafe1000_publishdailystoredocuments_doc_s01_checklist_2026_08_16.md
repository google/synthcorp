# Store s01 Opening and Closing Checklist Reference

Operational baseline for Store s01 across the 2026-08-01 to 2026-08-15 audit window (simulation timestamp: 2026-08-16 15:30:00, timezone `America/Los_Angeles`).

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Daily register close record in `pos_s01_z_reports` (45 rows total, exactly 3 runs per day). |
| Drawer Count | Physical cash audit recorded in `cash_drawer_counts` (288 company-wide sessions). |
| Sanitation Check | Food safety and area hygiene audit logged in `sanitation_checks` (256 system-wide logs). |
| Opening Window | Morning preparation shift starting at 05:30 as configured in `shift_templates`. |

## Metrics and Thresholds

- **Cash drawer variance** = `actual_cash` − `expected_cash` in `int_cash_variances`. Cumulative variance across 144 network audit records is -$6.00; threshold for escalation is any absolute variance > $0.00.
- **Daily settlement audit** = SUM(`amount`) in `pos_s01_tenders` ($21,849.27 across 1,877 tenders) vs SUM(`total_amount`) in `pos_s01_tickets` ($20,449.93 across 1,933 tickets).
- **Opening routine completion** = Time punch verification from `shift_assignments` matching the 05:30 template start in `shift_templates`; punches after 05:45 trigger a late checklist warning.
- **Daily sanitation cadence** = COUNT(`check_id`) from `sanitation_checks` logged between 2026-08-01 and 2026-08-16; minimum requirement is 2 completed checks per store operational day.

## Status Encodings

| Stored value | Meaning | Checklist state |
| --- | --- | --- |
| `BALANCED` | Register tender equals physical drawer count in `register_reconciliations` | Complete |
| `OUT_OF_BALANCE` | Variance detected between `cash_drawer_counts` and POS transactions | Flagged |
| `PENDING_Z` | Shift closed but missing matching record in `pos_s01_z_reports` | Incomplete |
| `SYNC_ERROR` | Terminal sync failure documented in `pos_sync_errors` (7 system occurrences) | Action Required |

## Reporting Caveats

- `store_tasks` and `store_task_completions` currently contain 0 rows; task verification queries must infer completion directly from `pos_s01_z_reports` and `sanitation_checks`.
- Store s01 register settlement logs end at 2026-08-15; queries for 2026-08-16 must not treat missing closing checklists as non-compliant before day completion.
- Exact POS sales tickets total 1,933 (`pos_s01_tickets`) with 4,686 line items (`pos_s01_ticket_items`) totaling $21,043.40 gross before discounts.
- All store timestamps must use `America/Los_Angeles` to prevent date-boundary mismatch during midnight register settlement.