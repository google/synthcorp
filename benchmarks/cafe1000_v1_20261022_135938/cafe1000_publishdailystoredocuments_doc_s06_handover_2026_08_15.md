# Store s06 Shift Handover Reference

Operational state at 2026-08-15 15:30:00 (America/Los_Angeles). Store s06 has 1,154 tickets ($12,164.92 gross revenue) and 28 Z-reports logged through 2026-08-14.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Handover Session | Active `register_sessions` interval linking a terminal to assigned shift staff. |
| Z-Report | Final balanced terminal closing record stored in `pos_s06_z_reports`. |
| Midday Cutover | Daily operational transition between shift templates (05:30 start to 13:00 handover). |
| Cash Drawer Count | Physical count entry in `cash_drawer_counts` submitted prior to handover. |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Value** = SUM(`pos_s06_tickets.gross_amount`) ÷ COUNT(`pos_s06_tickets.ticket_id`). Store s06 baseline is $10.54 (1,154 tickets totaling $12,164.92).
- **Item Attach Rate** = COUNT(`pos_s06_ticket_items.item_id`) ÷ COUNT(`pos_s06_tickets.ticket_id`). Store s06 baseline is 2.42 items per ticket (2,789 items totaling $12,530.25).
- **Tender-to-Sales Ratio** = SUM(`pos_s06_tenders.amount`) ÷ SUM(`pos_s06_tickets.gross_amount`). Store s06 realized 1.06 ($12,895.14 across 1,116 tenders vs $12,164.92 gross sales) due to collected tips and service charges.
- **Drawer Discrepancy Threshold** = ABS(`cash_drawer_counts.amount` − `register_reconciliations.expected_amount`) > $10.00 triggers immediate manager audit.

## 3. Status Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `OPEN` | Active midday session awaiting shift handover. | Yes |
| `CLOSED` | Shift session completed and reconciled with Z-report. | Yes |
| `RECONCILED` | Drawer count verified against `register_reconciliations`. | Yes |
| `DISCREPANT` | Drawer variance exceeds the $10.00 tolerance limit. | No |

## 4. Reporting Caveats

- `pos_s06_tickets` and `pos_s06_z_reports` cover closed dates 2026-08-01 through 2026-08-14; unclosed 2026-08-15 midday tickets remain in stage tables until EOD close.
- Exactly 28 Z-reports exist for store s06, representing two active terminal closures per day over the 14-day reporting window.
- Scheduled shifts originate from `shift_templates` spanning 05:30 to 13:00; time punches after 13:00 post to the afternoon shift block.
- Total recorded tenders ($12,895.14) exceed gross ticket items ($12,530.25) because tip pools ($160.06 network daily average) settle through POS tenders.