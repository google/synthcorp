# Store s05 Shift Handover Reference Note

Operational handover metrics and register status for Store s05 as of simulation timestamp 2026-08-22 15:30:00 (America/Los_Angeles). Through 2026-08-21, Store s05 logged 1,793 tickets ($19,971.23 gross revenue, average ticket $11.14), 4,522 ticket items ($20,513.70), 1,735 tenders ($21,195.31), and 42 Z-reports.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | POS terminal session logged in `register_sessions` bounded by opening and closing cash counts. |
| Shift Template | Scheduled work block; opening shift starts at 05:30 and midday handover transition starts at 13:00. |
| Z-Report | Final end-of-day register balancing report recorded in `pos_s05_z_reports` (42 runs through 2026-08-21). |
| Drawer Reconciliation | Cash drawer count balancing stored in `register_reconciliations` and `cash_drawer_counts`. |

## Bespoke Metrics & Thresholds

- **Average Ticket**: Calculated as `SUM(total_amount) / COUNT(ticket_id)` from `pos_s05_tickets`; Store s05 baseline is $11.14 across 1,793 transactions.
- **Item Intensity**: Calculated as `COUNT(item_id) / COUNT(ticket_id)` via `pos_s05_ticket_items`; Store s05 baseline sits at 2.52 items/ticket (4,522 lines).
- **Tender Coverage**: Ratio of `COUNT(tender_id)` to `COUNT(ticket_id)` using `pos_s05_tenders`; store baseline sits at 0.968 (1,735 tenders).
- **Cash Variance**: Evaluated as `actual_cash - expected_cash` in `int_cash_variances`; alert triggers when non-zero (chain benchmark $-0.07 across 252 records).

## Status Encodings

| Stored Value | Meaning | Counts in Cash Total |
| --- | --- | --- |
| `OPEN` | Active register session currently processing counter transactions. | No |
| `RECONCILED` | Balanced drawer matching physical count against `register_reconciliations`. | Yes |
| `CLOSED` | Completed session terminated with an audited `pos_s05_z_reports` entry. | Yes |
| `ZREL` | Reconciled zero-balance loyalty transaction indicator. | No |

## Reporting Caveats

- `pos_s05_z_reports` contains 42 completed records ending 2026-08-21; 2026-08-22 intraday sessions remain open until close-of-business polling.
- Shift staffing spans 05:30 to 13:00 templates; timestamps at 15:30:00 fall into the afternoon coverage block.
- System-wide `register_sessions` total 402 records against 396 `cash_drawer_counts` and 396 `register_reconciliations`; 6 sessions remain unreconciled chain-wide.
- Digital delivery channels (DD: 1,248 orders; UE: 1,179 orders) bypass `pos_s05_tenders` and reconcile exclusively through external partner statements.