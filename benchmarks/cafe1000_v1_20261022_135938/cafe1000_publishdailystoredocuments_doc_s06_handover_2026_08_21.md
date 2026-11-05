# Store s06 Shift Handover Reference Note

Midday shift handover and register status reference for store s06 at simulation timestamp 2026-08-21 15:30:00 (operational window 2026-08-01 through 2026-08-21).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Operational transition occurring at 15:30:00, covering morning shift closure and afternoon shift handoff. |
| Z-Report | End-of-day or shift register closing report stored in `pos_s06_z_reports` and `pos_z_reports`. |
| Tender Reconciliation | Matching raw tender sums from `pos_s06_tenders` against drawer reconciliation records in `register_reconciliations`. |
| Shift Assignment | Scheduled partner coverage defined in `shift_assignments` and clocked via `time_punches`. |

## 2. Bespoke Metric Formulas & Thresholds

- **Store s06 POS Ticket Count**: COUNT(`pos_s06_tickets`) = 1,692 tickets totaling $18,671.20 gross revenue (average ticket $11.03).
- **Store s06 Item Attachment**: COUNT(`pos_s06_ticket_items`) ÷ COUNT(`pos_s06_tickets`) = 4,248 items ÷ 1,692 tickets = 2.51 items/ticket (total item amount $19,232.50, average $4.53).
- **Store s06 Tender Settlement Total**: SUM(`amount`) across 1,632 `pos_s06_tenders` = $19,869.19 (average tender $12.17).
- **Systemwide Cash Drawer Variance**: SUM(`variance_amount`) in `int_cash_variances` across 234 rows = -$18.00 (average -$0.08/drawer count).

## 3. Register & System Encodings

| Stored Value | Table / Meaning | Ground-Truth Count | Counts in Shift Sales |
| --- | --- | --- | --- |
| `pos_s06_z_reports` | Z-reports finalized for store s06 | 40 rows | Yes |
| `registers` | Total POS hardware terminals across stores | 18 rows | Yes |
| `pos_terminal_configs` | Active POS terminal configuration profiles | 18 rows | Yes |
| `pos_sync_errors` | Unresolved terminal synchronization errors | 10 rows | No |

## 4. Reporting Caveats

- `pos_s06_z_reports` contains 40 rows through 2026-08-20; the midday shift on 2026-08-21 is open and not yet closed into a Z-report.
- Chainwide, 378 `cash_drawer_counts` and 378 `register_reconciliations` exist for 378 `register_sessions`.
- Raw modifier revenue for store s06 items is tracked globally in `receipt_line_modifiers` (27,984 rows, $20,313.45) and `pos_modifiers_raw` (27,290 rows, $19,827.65).
- All timestamps evaluate within timezone `America/Los_Angeles`.