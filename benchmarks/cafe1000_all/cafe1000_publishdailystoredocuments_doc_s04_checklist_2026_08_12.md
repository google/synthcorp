# Store s04 Opening and Closing Checklist Reference

Operational checklist rules covering daily opening procedures, register settlements, and sanitation verification for store s04 in timezone `America/Los_Angeles`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Task | Tasks configured via `store_task_templates` (12 templates chain-wide) preceding the 05:30 shift template. |
| Z-Report Settlement | POS end-of-day register closing report recorded in `pos_s04_z_reports` (22 rows). |
| Sanitation Check | Food safety and facility cleaning log entry tracked in `sanitation_checks` (192 rows chain-wide). |
| Drawer Reconciliation | Variance audit matching `cash_drawer_counts` (216 rows) against `register_reconciliations`. |

## 2. Bespoke Metrics & Thresholds

- **Register Cash Variance** = `cash_drawer_counts.counted_amount` − `register_reconciliations.expected_amount`. Monitored via `int_cash_variances` (72 rows, total -$19.00, average -$0.26).
- **Store s04 Ticket Average** = SUM(`pos_s04_tickets.amount`) ÷ COUNT(`pos_s04_tickets.ticket_id`), tracking at $10.23 across 946 tickets ($9,674.91 gross revenue).
- **Sanitation Completion Target** = COUNT(`sanitation_checks.check_id`) per business day. System logs 192 inspections across all stores from 2026-08-01 to 2026-08-12.
- **Tender-to-Item Ratio** = COUNT(`pos_s04_tenders.tender_id`) ÷ COUNT(`pos_s04_ticket_items.item_id`), yielding 897 tenders ($10,179.84) across 2,242 line items ($9,953.75).

## 3. Status Encodings

| Stored value | Meaning | Settlement impact |
| --- | --- | --- |
| `ZREL` | Reconciled register batch closed with Z-report generated (22 rows for s04). | Counts |
| `ACTIVE_L2` | Verified sanitation check passing standard operational thresholds. | Counts |
| `OPEN` | Unsettled register session (`register_sessions`) or pending drawer count. | Excluded |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` have 0 rows; opening/closing checklist auditing relies directly on `pos_s04_z_reports` and `sanitation_checks`.
- Store s04 register settlements cover 2026-08-01 to 2026-08-11 (22 Z-reports total, exactly 2 daily), with 2026-08-12 unclosed as of simulation time 15:30:00.
- Store s04 gross tender volume ($10,179.84) exceeds ticket amount totals ($9,674.91) due to tax line exclusions in raw ticket headers.
- Earliest scheduled store shift starts at 05:30 and latest morning template ends at 13:00 according to `shift_templates`.