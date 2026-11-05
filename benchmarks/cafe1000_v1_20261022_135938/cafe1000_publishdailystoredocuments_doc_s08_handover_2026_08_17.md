# Store s08 Shift Handover Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS operating interval in `register_sessions`, balanced via `cash_drawer_counts`. |
| Z-Report | Final end-of-day register reconciliation record stored in `pos_s08_z_reports` (32 total rows). |
| Midday Handover | Shift transition window occurring at 13:00 per `shift_templates` (05:30 to 13:00). |
| Tender Discrepancy | Variance between `pos_s08_tenders` tender totals and drawer cash counts. |

## Bespoke Metrics

- **Average Ticket Gross** = SUM(`pos_s08_tickets`.`amount`) ÷ COUNT(`pos_s08_tickets`.`ticket_id`); baseline is $10.45 across 1,436 tickets ($15,005.43 total).
- **Item Attach Rate** = COUNT(`pos_s08_ticket_items`.`item_id`) ÷ COUNT(`pos_s08_tickets`.`ticket_id`); baseline is 2.41 items/ticket (3,458 items total, $15,472.25 gross).
- **Tender Realization Rate** = SUM(`pos_s08_tenders`.`amount`) ÷ SUM(`pos_s08_tickets`.`amount`); store s08 realized $16,031.70 across 1,388 tender rows (target = 1.00).
- **Cash Drawer Variance** = `cash_drawer_counts`.`actual_amount` − `cash_drawer_counts`.`expected_amount`; flagged when absolute variance > $0.00.

## Status Encodings

| Stored Value | Meaning | Counts Toward Daily Sales |
| --- | --- | --- |
| `OPEN` | Active midday drawer session in `register_sessions`. | No |
| `CLOSED` | Balanced and finalized session with completed reconciliation. | Yes |
| `Z_FINAL` | Session closed with generated record in `pos_s08_z_reports`. | Yes |
| `RECON_VAR` | Unbalanced reconciliation in `register_reconciliations`. | Yes |

## Reporting Caveats

- Operating window for `pos_s08_tickets` and `pos_s08_z_reports` runs 2026-08-01 through 2026-08-16; current simulation date 2026-08-17 15:30:00 midday sessions remain unfinalized.
- Across the store network (18 registers, 26 stores), store s08 has 32 completed Z-reports across 16 operating days.
- Labor hours and punches are tracked in `time_punches` (1,044 total chain rows) matching `shift_assignments`; midday shift template cuts off at 13:00 America/Los_Angeles.
- Offline tender queues in `pos_sync_errors` (8 chain-wide rows) must be resolved before executing register close queries.