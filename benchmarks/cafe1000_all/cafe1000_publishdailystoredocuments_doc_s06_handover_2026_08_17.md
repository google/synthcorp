# Store s06 Shift Handover Reference Note

Operational status and register session audit for Store s06 through simulation timestamp 2026-08-17 15:30:00 (America/Los_Angeles).

## Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Shift transition occurring between morning open (template 05:30) and close (template 13:00+). |
| POS Raw Batch | Raw register capture staged in `pos_s06_tickets` and reconciled against `pos_s06_z_reports`. |
| Cash Variance | Discrepancy logged between `cash_drawer_counts` and system `register_reconciliations`. |
| Tip Pool Split | Shift gratuity accumulated in `tip_pools` prior to payroll allocation. |

## Bespoke Metric Formulas & Thresholds

- **Store s06 Ticket Gross** = SUM(`pos_s06_tickets.gross_amount`); totals $14,262.60 across 1,341 tickets (avg $10.64).
- **Store s06 Tender Settlement** = SUM(`pos_s06_tenders.amount`); totals $15,159.67 across 1,295 tenders (avg $11.71).
- **Line Modifier Attach** = `pos_s06_ticket_items` total $14,691.95 across 3,261 lines (avg $4.51/item).
- **System Drawer Variance** = `cash_drawer_counts.actual_amount` - `register_reconciliations.expected_amount`; network cash variance across 162 records is -$15.00.

## Register & Session Status Encodings

| Stored Value | Meaning | Counts Toward Shift Sales |
| --- | --- | --- |
| `pos_s06_z_reports` | End-of-day register balancing batch (32 rows logged 2026-08-01..2026-08-16). | Yes |
| `receipt_voids` | Cancelled pre-tender transactions (255 network rows). | No |
| `refunds` | Settled post-tender reversals (32 network rows, $168.00 total). | Deducted |
| `pos_sync_errors` | Unreconciled network terminal payload errors (8 rows logged). | Pending Review |

## Reporting Caveats

- Store s06 Z-reports cover 2026-08-01 through 2026-08-16 (32 batches); midday transactions for 2026-08-17 remain in open active register sessions.
- Network food safety logs (`view_food_safety_log_summary_2026_08_17`) recorded 2 checks; water filter maintenance occurred on 2026-08-07 and 2026-08-14 (32 total changes).
- Shift assignment coverage derives from 1,044 network `time_punches` and 1,044 `break_records` across 112 active employees.
- Delivered channel orders (`dd_orders` 969 rows, `ue_orders` 897 rows) dispatch externally and bypass local register drawer balancing.