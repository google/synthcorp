# Store s08 Opening and Closing Checklist Reference

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Terminal end-of-day register settlement record logged in `pos_s08_z_reports` (42 rows generated). |
| Drawer Reconciliation | Variance check between counted tender and expected cash recorded in `register_reconciliations`. |
| Sanitation Check | Food safety and surface cleaning inspection verified in `sanitation_checks` (352 system records). |
| Opening Window | Morning prep period governed by `shift_templates` starting at 05:30. |

## Bespoke Metrics and Thresholds

- **Cash Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`. Network aggregate logged in `int_cash_variances` is -$18.00 across 252 counts (average -$0.07).
- **Settlement Tender Capture** = SUM(`pos_s08_tenders.amount`) ÷ SUM(`pos_s08_tickets.amount`). Store s08 captured $22,275.28 across 1,849 tenders over $20,866.41 across 1,910 tickets.
- **Item Sales Intensity** = SUM(`pos_s08_ticket_items.amount`) ÷ COUNT(`pos_s08_tickets.ticket_id`). Store s08 generated $21,495.05 across 4,767 items ($4.51 average line).
- **Sanitation Frequency Threshold** = COUNT(`sanitation_checks.check_id`) per operating day. Earliest check recorded 2026-08-01, latest 2026-08-22.

## Status Encodings

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `CLOSED` | Shift finalized with matching drawer counts; feeds `register_reconciliations`. | Yes |
| `OPEN` | Active drawer session initiated during morning checklist (earliest template 05:30). | No |
| `ZREL` | Reconciled settlement release code verified during end-of-day Z-report generation. | Yes |
| `VOID` | Voided register line or ticket logged in `receipt_voids` (330 chain records). | No |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist verification must be derived directly from `sanitation_checks` (352 rows) and `pos_s08_z_reports` (42 rows).
- Store s08 operational reports span 2026-08-01 through 2026-08-21 for completed Z-reports; simulation timestamp 2026-08-22 15:30:00 contains open afternoon sessions.
- Cash reconciliation tables (`cash_drawer_counts` and `register_reconciliations`) maintain exactly 396 rows each across all 24 active terminals.
- Shift timing aligns strictly to `shift_templates` range 05:30 to 13:00; punches recorded before 05:30 do not trigger opening checklist templates.