# Store s08 Opening & Closing Checklist Reference

Operational checklist audit covering store s08 from 2026-08-01 through 2026-08-12 (simulation timestamp 2026-08-13 15:30:00).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final register settlement report stored in `pos_s08_z_reports` (24 rows total). |
| Drawer Count | Cash drawer audit recorded in `cash_drawer_counts` and `register_reconciliations`. |
| Sanitation Check | Food safety and cleaning inspection logged in `sanitation_checks` (chain volume: 208 rows). |
| Shift Window | Opening shift assignment derived from `shift_templates` spanning 05:30 to 13:00. |

## 2. Metrics

- **Drawer Variance** = `cash_drawer_counts.counted_amount` − `cash_drawer_counts.expected_amount`. Variance threshold is $0.00.
- **Average Ticket (Store s08)** = SUM(`pos_s08_tickets.total_amount`) ÷ COUNT(`ticket_id`). Baseline is $10.10 across 1,060 tickets ($10,708.88 gross).
- **Settlement Verification Volume** = COUNT(`pos_s08_z_reports.report_id`). Expects exactly 2 per trading day; store s08 has 24 reports across 12 operational days.
- **Tender Capture Volume** = COUNT(`pos_s08_tenders.tender_id`). Store s08 captured 1,025 tenders totaling $11,443.02 (average tender $11.16).

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Task or settlement verified and closed. | Yes |
| `PENDING` | Active session awaiting register closing or count. | No |
| `VARIANCE` | Drawer or tender discrepancy flagged for review. | Yes |
| `EXEMPT` | Task excused by operational waiver. | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task reporting must query `pos_s08_z_reports`, `sanitation_checks`, and `register_reconciliations` directly.
- The 2026-08-13 closing checklist is incomplete as of simulation time 15:30:00; s08 Z-reports run strictly through 2026-08-12.
- Total tender gross ($11,443.02) exceeds ticket gross ($10,708.88) due to tip adjustments and multi-tender splits recorded in `pos_s08_tenders`.
- Shift opening routines scheduled at 05:30 require prior-day closing verification before morning register sessions can initialize.