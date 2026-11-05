# Store s06 Shift Handover Reference Note

Midday operational status for Store s06 at simulation timestamp 2026-08-13 15:30:00 (America/Los_Angeles).

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active or completed POS terminal drawer session in `register_sessions`. |
| Z-Report | Final end-of-day register audit record stored in `pos_s06_z_reports`. |
| Midday Handover | Operational shift change between morning (05:30) and afternoon coverage. |
| Drawer Variance | Difference between counted cash and system ledger during reconciliation. |

## Operational Metrics

- **Average Ticket Amount** = SUM(`pos_s06_tickets.total_amount`) ÷ COUNT(`pos_s06_tickets.id`). Baseline benchmark is $10.29 across 993 recorded tickets ($10,214.68 gross).
- **Item Attach Rate** = COUNT(`pos_s06_ticket_items.id`) ÷ COUNT(`pos_s06_tickets.id`). Store s06 benchmark is 2.37 items/ticket (2,356 items totaling $10,533.05).
- **Tender Realization Ratio** = SUM(`pos_s06_tenders.tender_amount`) ÷ SUM(`pos_s06_tickets.total_amount`). Baseline is 1.06 ($10,838.67 tenders across 961 rows).
- **POS Sync Exception Count** = COUNT(`pos_sync_errors.id`). Threshold is 0; network has 7 logged sync exceptions system-wide.

## Status Encodings

| Stored Value | Meaning | Counts Toward Shift Totals |
| --- | --- | --- |
| `OPEN` | Active register session currently accepting customer transactions. | Yes |
| `CLOSED` | Register session terminated pending cash drawer count submission. | Yes |
| `RECONCILED` | Terminal count verified against `register_reconciliations` ledger. | Yes |
| `ERROR` | Unsynchronized terminal batch requiring manual ticket audit. | No |

## Reporting Caveats

- Store s06 historical Z-reports cover 24 completed closures from 2026-08-01 through 2026-08-12; records for 2026-08-13 remain unclosed at handover.
- Tenders log 961 transactions against 993 tickets due to multi-item consolidation or unfulfilled draft tickets.
- Staffing schedules follow `shift_templates` starting at 05:30 and transitioning through midday relief at 13:00.
- All timestamps reflect `America/Los_Angeles` local store time; do not offset to UTC when filtering handover cutoffs.