# Store s02 Shift Handover Reference Note

Store s02 operational baseline as of 2026-08-22 15:30:00 America/Los_Angeles: 2,676 tickets, 6,712 ticket items, 2,582 tenders, and 63 Z-reports logged through 2026-08-21.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Terminal operating period recorded in `register_sessions`, balanced against `cash_drawer_counts`. |
| Z-Report | Final register daily reconciliation batch in `pos_s02_z_reports` summarizing total receipts and drawer totals. |
| Shift Coverage | Staffing fulfillment calculated from `shift_assignments` against clock-in events in `time_punches`. |
| Daypart Handover | Midday operational changeover linking the opening shift (05:30) to afternoon coverage (13:00). |

## 2. Bespoke Metrics

- **Average Ticket Value** = SUM(`pos_s02_tickets.amount`) ÷ COUNT(`pos_s02_tickets.ticket_id`). Store s02 baseline is $11.02 ($29,485.75 gross across 2,676 tickets).
- **Item Attach Rate** = COUNT(`pos_s02_ticket_items.item_id`) ÷ COUNT(`pos_s02_tickets.ticket_id`). Store s02 baseline is 2.51 items/ticket (6,712 items across 2,676 tickets).
- **Tender Collection Ratio** = SUM(`pos_s02_tenders.amount`) ÷ SUM(`pos_s02_tickets.amount`). Store s02 realization ratio is 1.061 ($31,283.68 collected vs $29,485.75 ticket base).
- **Cash Discrepancy** = ABS(`cash_drawer_counts.amount` − `register_reconciliations.expected_amount`). Tolerable midday discrepancy threshold is $0.00.

## 3. Status and Encoding Rules

| Stored Value | Meaning | Counts Toward Daily Sales |
| --- | --- | --- |
| `Z_CLOSED` | Session closed, counted, and balanced via `pos_s02_z_reports` (63 logged). | Yes |
| `ACTIVE` | Register session open; pending midday count in `cash_drawer_counts`. | No |
| `VOID` | Cancelled transaction captured in `receipt_voids` (330 chain-wide). | No |
| `REFUND` | Settled return item captured in `refunds` (40 chain-wide, $264.00 gross). | No |

## 4. Reporting Caveats

- POS tables (`pos_s02_tickets`, `pos_s02_tenders`, `pos_s02_z_reports`) cover closed dates 2026-08-01 through 2026-08-21; active 2026-08-22 midday receipts remain uncommitted to batch exports.
- Tender collections ($31,283.68) exceed gross ticket revenue ($29,485.75) due to tips and multi-tender splits recorded in `pos_s02_tenders`.
- Shift handover transitions follow `shift_templates` spanning opening at 05:30 to changeover at 13:00.