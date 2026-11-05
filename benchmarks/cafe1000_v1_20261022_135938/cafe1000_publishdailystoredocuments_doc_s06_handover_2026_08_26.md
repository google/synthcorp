# Store s06 Shift Handover Reference

Operational state for Store s06 through simulation timestamp 2026-08-26 15:30:00 (America/Los_Angeles).

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Terminal operating period tracked in `register_sessions` (474 chain records). |
| Z-Report | End-of-day POS drawer balancing report; Store s06 has 50 entries in `pos_s06_z_reports`. |
| Drawer Count | Cash drawer audit submission logged in `cash_drawer_counts` (468 records). |
| Shift Window | Labor schedule band set in `shift_templates` (bounds: 05:30 to 13:00). |

## Bespoke Metrics

- **Average Ticket Value** = SUM(`pos_s06_tickets.gross_revenue`) ÷ COUNT(`pos_s06_tickets.ticket_id`). Store s06 average is $11.70 across 2,091 tickets ($24,455.19 total).
- **Item Attachment Rate** = COUNT(`pos_s06_ticket_items.item_id`) ÷ COUNT(`pos_s06_tickets.ticket_id`). Store s06 registers 2.65 items/ticket (5,537 items across 2,091 tickets).
- **Average Tender Settlement** = SUM(`pos_s06_tenders.amount`) ÷ COUNT(`pos_s06_tenders.tender_id`). Store s06 posts $12.89 per tender across 2,021 tenders ($26,056.09 total).
- **Session Variance Backlog** = COUNT(`register_sessions.session_id`) − COUNT(`register_reconciliations.reconciliation_id`). System backlog is exactly 6 open sessions (474 minus 468).

## Status Encodings

| Stored Value | Meaning | Counts Toward Sales |
| --- | --- | --- |
| `ZREL` | Loyalty zero-cost reward redemption line | No |
| `VOID` | Cancelled item in `pos_voids_raw` (348 system rows) | No |
| `SETTLED` | Completed tender in `pos_s06_tenders` (2,021 rows) | Yes |
| `RECONCILED` | Balanced drawer count in `register_reconciliations` (468 rows) | Yes |

## Reporting Caveats

- `pos_s06_z_reports` cover 2026-08-01 through 2026-08-25; August 26 reports remain open until end-of-day.
- Chain reconciliation tables (`register_reconciliations` and `cash_drawer_counts`) log 468 rows, lagging active `register_sessions` (474 rows) by 6 midday registers.
- All store shifts map to timezone `America/Los_Angeles` with template bounds from 05:30 to 13:00.
- Total executed transactions across operational simulation pipelines stand at 2,876.