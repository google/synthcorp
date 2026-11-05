# Store s08 Shift Handover Reference Note

Midday operational handover and terminal balancing reference for Store s08 as of simulation timestamp 2026-08-16 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Terminal shift block tracked in `register_sessions` (288 total system records), audited via `register_reconciliations`. |
| Z-Report | Final shift settlement reading stored in `pos_s08_z_reports` (30 runs across operational window). |
| Drawer Count | Cash drawer audit logged in `cash_drawer_counts` at midday shift exchange and end-of-day close. |
| Midday Relief | Shift transition from morning open (template 05:30) to afternoon swing (template 13:00) under `shift_templates`. |

## Bespoke Metrics & Thresholds

- **Average Ticket** = `pos_s08_tickets.gross_amount` ÷ COUNT(`pos_s08_tickets.ticket_id`); s08 baseline is $10.41 (1,339 tickets totaling $13,932.49).
- **Line Item Attach** = COUNT(`pos_s08_ticket_items.item_id`) ÷ COUNT(`pos_s08_tickets.ticket_id`); s08 baseline is 2.40 items/ticket (3,217 items totaling $14,377.90, average $4.47).
- **Tender Yield** = SUM(`pos_s08_tenders.amount`) ÷ COUNT(`pos_s08_tenders.tender_id`); s08 baseline is $11.50 (1,294 tenders totaling $14,879.49).
- **Cash Variance Limit** = ABS(SUM(`int_cash_variances.variance_amount`)); network tolerance threshold is $0.00 (aggregate variance across 144 records is -$6.00, averaging -$0.04).

## Status Encodings

| Stored Value | Meaning | Counts Toward Shift Handover |
| --- | --- | --- |
| `OPEN` | Active register session processing transactions | Yes |
| `CLOSED` | Session terminated awaiting reconciliation | Yes |
| `RECONCILED` | Drawer count verified against tender receipts | Yes |
| `ZREL` | Released register session with audit clearance | Yes |
| `VOID` | Canceled transaction line; excluded from tender yield | No |

## Reporting Caveats

- `pos_s08_tickets`, `pos_s08_tenders`, and `pos_s08_z_reports` cover 2026-08-01 through 2026-08-15; records for 2026-08-16 remain open until final batch close.
- Exactly 30 Z-reports exist for s08 across the 15-day period, reflecting exactly 2 balanced register sessions per calendar day.
- Shift scheduling maps to `shift_assignments` (975 records network-wide) with start slots between 05:30 and 13:00.
- Global register configuration is constrained to 18 active terminals (`pos_terminal_configs`).