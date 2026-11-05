# Store s05 Shift Handover Reference Note

Store s05 shift handover state as of simulation timestamp 2026-08-10 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Transition between morning shift (template 05:30) and afternoon shift (template 13:00). |
| Register Session | Active POS drawer open period tracked in `register_sessions` and cleared via `pos_z_reports`. |
| Drawer Count | Cash drawer tally entered in `cash_drawer_counts` against `register_reconciliations`. |
| Attach Ratio | Sold item density calculated as `pos_s05_ticket_items` count per `pos_s05_tickets` row. |

## 2. Bespoke Metrics & Formulas

- **Average Ticket Amount** = `SUM(pos_s05_tickets.amount)` ÷ `COUNT(pos_s05_tickets.ticket_id)`. Store s05 benchmark is $9.74 across 752 closed tickets ($7,321.97 gross through 2026-08-09).
- **Tender Realization Rate** = `SUM(pos_s05_tenders.amount)` ÷ `SUM(pos_s05_tickets.amount)`. Store s05 captured $7,716.04 across 723 tenders against $7,321.97 in ticket totals.
- **Item Attach Density** = `COUNT(pos_s05_ticket_items.item_id)` ÷ `COUNT(pos_s05_tickets.ticket_id)`. Store s05 baseline is 2.30 (1,728 line items across 752 tickets).
- **Cash Variance Threshold** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`. Variance logged in `int_cash_variances`; threshold is $0.00.

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Shift Sales |
| --- | --- | --- |
| `CLOSED` | Register session closed with verified Z-report. | Yes |
| `OPEN` | Active register session currently accepting customer tenders. | Yes |
| `RECONCILED` | Balanced drawer count in `register_reconciliations`. | Yes |
| `ERROR` | Terminal failure logged in `pos_sync_errors` (3 network events). | No |

## 4. Operational & Coverage Summary

- **Staffing Coverage**: Morning shifts opened at 05:30; midday changeover aligned with the 13:00 template (`shift_templates`). Network schedule covers 596 assignments (`shift_assignments`).
- **Registers & Reconciliations**: Network has 18 active registers across stores, logging 180 completed `register_sessions`, 180 `cash_drawer_counts`, and 180 `register_reconciliations`. Store s05 accumulated 18 `pos_s05_z_reports` through 2026-08-09.
- **Midday Event**: Health inspection conducted 2026-08-10 10:00:00 with 3 items in `inspection_findings`.

## 5. Reporting Caveats

- `pos_s05_tickets` and `pos_s05_z_reports` reflect closed days through 2026-08-09; midday 2026-08-10 live transactions remain unbatched in `register_sessions`.
- Tender gross ($7,716.04) exceeds ticket totals ($7,321.97) due to tip adjustments and multi-tender splits.
- Network-level `pos_sync_errors` (3 records) must be audited prior to posting shift journal entries.