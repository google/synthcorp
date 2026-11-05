# Store s04 Shift Handover Reference

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS terminal operation between opening float and closing count in `register_sessions`. |
| Z-Report | Terminal closeout reconciliation stored in `pos_s04_z_reports` (20 rows through 2026-08-10). |
| Midday Handover | Midday operational shift exchange executed at simulation timestamp 2026-08-11 15:30:00. |
| Drawer Reconciliation | Cash comparison between physical count in `cash_drawer_counts` and balance in `register_reconciliations`. |

## Metrics & Thresholds

- **Average Ticket** = SUM(`pos_s04_tickets.amount`) ÷ COUNT(`pos_s04_tickets.ticket_id`); s04 historical baseline is $10.19 across 864 tickets ($8,808.18 total).
- **Line Item Average** = SUM(`pos_s04_ticket_items.amount`) ÷ COUNT(`pos_s04_ticket_items.item_id`); s04 baseline is $4.42 across 2,050 line items ($9,065.45 total).
- **Tender Amount Average** = SUM(`pos_s04_tenders.amount`) ÷ COUNT(`pos_s04_tenders.tender_id`); s04 baseline is $11.31 across 818 tenders ($9,248.11 total).
- **Shift Punctuality Window** = Scheduled time in `shift_templates` (earliest 05:30, latest 13:00) minus clock time in `time_punches` (663 chain rows).

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `05:30` | Morning opening shift template start in `shift_templates`. | Yes |
| `13:00` | Midday handover shift template start in `shift_templates`. | Yes |
| `pos_s04_z_reports` | Closed daily register audit settlement (20 batches through 2026-08-10). | Yes |
| `pos_sync_errors` | Terminal communication failure flag (3 rows logged system-wide). | No |

## Reporting Caveats

- `pos_s04_z_reports` covers 2026-08-01 through 2026-08-10; 2026-08-11 midday sessions remain open at 15:30:00.
- Stored gross tender value in `pos_s04_tenders` ($9,248.11) exceeds ticket revenue ($8,808.18) due to tip allocations and multi-tender splits.
- Chain-wide `pos_sync_errors` contains 3 records; check local terminal queue before confirming final reconciliation.
- Staff coverage reflects 663 shift assignments matched 1:1 against time punches and break records chain-wide.