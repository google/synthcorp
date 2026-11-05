# Store s01 Opening and Closing Checklist Reference

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register settlement export (`pos_s01_z_reports`, 78 rows). |
| Cash Drawer Count | Opening float and closing drawer physical audit in `cash_drawer_counts` (486 network rows). |
| Register Reconciliation | Balancing session cash against payment transactions (`register_reconciliations`, 486 network rows). |
| Sanitation Check | Food safety and cleaning routine record captured in `sanitation_checks` (432 network rows). |

## Bespoke Metrics

- **Register Cash Variance** = `actual_cash` − `expected_cash` from `register_reconciliations`. Aggregated network cash variance is -$37.00 across 342 records in `int_cash_variances` (average -$0.11).
- **Store s01 Settlement Sales** = SUM(`amount`) from `pos_s01_tickets` ($39,171.43 gross across 3,360 tickets; average ticket $11.66).
- **Tender Balancing Total** = SUM(`amount`) from `pos_s01_tenders` ($41,730.39 across 3,265 payments; average $12.78).
- **Food Safety Routine Compliance** = COUNT(`id`) from `sanitation_checks` during the operating window 2026-08-01 through 2026-08-27.

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `COMPLETED` | Task or sanitation routine fully performed | Yes |
| `ZREL` | Verified register release and settlement report posted | Yes |
| `OPEN` | Shift, drawer session, or checklist task underway | No |
| `VARIANCE` | Register drawer mismatch flagged during settlement | No |

## Reporting Caveats

- Task tables `store_tasks`, `store_task_completions`, and `ops_mart_task_compliance` contain 0 rows; checklist audit queries must join `pos_s01_z_reports` and `sanitation_checks`.
- Store s01 POS exports run from 2026-08-01 to 2026-08-26, ending prior to the 2026-08-27 15:30:00 simulation timestamp.
- Store s01 gross tender totals ($41,730.39) exceed ticket gross revenue ($39,171.43) due to tips, tender-level splits, and modifier surcharges ($40,293.40 across items).
- All store s01 shifts and registers are keyed to the `America/Los_Angeles` time zone.