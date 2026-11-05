# Store s06 Opening and Closing Checklist Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | POS end-of-day register settlement generated in `pos_s06_z_reports` (20 rows, 2026-08-01 to 2026-08-10). |
| Drawer Reconciliation | Verification comparing physical drawer audit in `cash_drawer_counts` against `pos_s06_tenders`. |
| Sanitation Check | Food safety and surface cleaning logs stored chain-wide in `sanitation_checks` (176 rows). |
| Shift Template | Shift boundary configured in `shift_templates` spanning earliest start 05:30 to latest start 13:00. |

## 2. Settlement & Task Metrics

- **Total Settled Tender** = SUM(`amount`) from `pos_s06_tenders`; store s06 equals $8,571.20 across 786 tender rows.
- **Ticket Sales Volume** = SUM(`total_amount`) from `pos_s06_tickets`; store s06 records $8,076.33 across 812 tickets (average ticket $9.95).
- **Line Item Subtotal** = SUM(`item_total`) from `pos_s06_ticket_items`; Store s06 records $8,337.80 across 1886 line items (average $4.42).
- **Settlement Batch Count** = COUNT(`id`) in `pos_s06_z_reports`; exactly 20 reconciliation runs between 2026-08-01 and 2026-08-10.

## 3. Checklist Task Status Encodings

| Stored value | Meaning | Counts toward completion |
| --- | --- | --- |
| `COMPLETED` | Step executed and signed off by shift lead. | Yes |
| `VARIANCE_LOGGED` | Drawer discrepancy recorded in `register_reconciliations`. | Yes |
| `PENDING` | Task created in schedule, awaiting closing verification. | No |
| `EXCUSED` | Sanitation task superseded by third-party maintenance. | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task auditing relies directly on `pos_s06_z_reports` and `sanitation_checks`.
- POS Z-reports for store s06 cover 2026-08-01 through 2026-08-10; queries evaluating 2026-08-11 return zero closed register runs.
- Tender settlements (786 rows) do not map 1:1 to tickets (812 rows) due to split payments and void exceptions.
- Opening procedures align to `shift_templates` opening window starting at 05:30 America/Los_Angeles.