# Store s07 Shift Handover Reference Note

Operational status for Store s07 as of 2026-08-19 15:30:00 covering register sessions, staffing coverage, and midday handover logs.

## Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Shift change transition governed by `shift_templates` spanning 05:30 opening to 13:00 turnover. |
| Register Session | Active POS terminal lifecycle logged in `register_sessions` closed prior to drawer balancing. |
| Drawer Variance | Difference between physical count and expected total recorded in `cash_drawer_counts`. |
| Tip Pool Run | Shift gratuity aggregation in `tip_pools` allocated across active time punches. |

## Metric Formulas and Thresholds

- **Average Ticket Value** = SUM(`pos_s07_tickets.amount`) ÷ COUNT(`pos_s07_tickets.ticket_id`). Store s07 baseline is $10.60 across 1,510 tickets ($15,999.52 total).
- **Average Tender Amount** = SUM(`pos_s07_tenders.amount`) ÷ COUNT(`pos_s07_tenders.tender_id`). Store s07 baseline is $11.69 across 1,457 tenders ($17,029.71 total).
- **Basket Line Depth** = COUNT(`pos_s07_ticket_items.item_id`) ÷ COUNT(`pos_s07_tickets.ticket_id`). Baseline is 2.41 items/ticket (3,646 items, $16,454.25 gross).
- **Reconciliation Variance Flag** = ABS(`cash_drawer_counts.cash_amount` − expected) > $10.00 requires supervisor escalation in `register_reconciliations`.

## Status Encodings

| Stored value | Meaning | Counts toward shift sales |
| --- | --- | --- |
| `CLOSED_Z` | Session closed via Z-report; Store s07 has 36 reports in `pos_s07_z_reports`. | Yes |
| `OPEN` | Current operational session in `register_sessions` actively taking orders. | Yes |
| `RECONCILED` | Balanced drawer count matching within tolerance in `register_reconciliations`. | No (Drawer audit) |
| `SYNC_ERROR` | Terminal sync interruption; 8 system-wide occurrences in `pos_sync_errors`. | Under investigation |

## Reporting Caveats

- Store s07 historical Z-reports (`pos_s07_z_reports`) cover 2026-08-01 through 2026-08-18 (36 reports); live midday transactions on 2026-08-19 remain unbatched.
- Staff coverage records in `shift_assignments` (1,164 chain rows) align to morning (05:30) and afternoon (13:00) shifts; midday handover evaluates punches through 15:30:00.
- Online orders fulfilled by Store s07 bypass terminal cash drawers and reconcile via delivery partner settlements rather than POS drawers.
- Drawer count records in `cash_drawer_counts` (342 chain rows) must match 1:1 against `register_reconciliations` before closing the safe.