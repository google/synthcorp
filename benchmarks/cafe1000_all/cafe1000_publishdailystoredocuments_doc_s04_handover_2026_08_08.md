# Store s04 Shift Handover Reference Note

Operational status for Store s04 through 2026-08-08 15:30:00 (America/Los_Angeles). Ground-truth POS activity: 609 tickets ($5,798.54), 1,376 ticket items ($5,968.25), and 572 tender records ($6,079.83).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Handover Session | Midday operational transition linking opening shifts (05:30 template) to afternoon coverage (13:00 template). |
| Z-Report Run | Formal end-of-day register closing in `pos_s04_z_reports` (14 total runs across 2026-08-01 to 2026-08-07). |
| Register Tender | Completed tender row in `pos_s04_tenders` representing settled customer payment (average $10.63). |
| Shift Match | Exact pairing of `shift_assignments`, `time_punches`, and `break_records` (477 records each chain-wide). |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Value** = SUM(`pos_s04_tickets.total_amount`) ÷ COUNT(`pos_s04_tickets.ticket_id`); s04 operational mean is $9.52.
- **Item Attach Rate** = COUNT(`pos_s04_ticket_items.item_id`) ÷ COUNT(`pos_s04_tickets.ticket_id`); s04 baseline is 2.26 items per ticket.
- **Tender Variance** = SUM(`pos_s04_tenders.amount`) − SUM(`pos_s04_tickets.total_amount`); cumulative variance equals +$281.29 ($6,079.83 tenders vs $5,798.54 tickets).
- **Break Compliance Ratio** = COUNT(`break_records.break_id`) ÷ COUNT(`shift_assignments.shift_id`); benchmark threshold is 1.00 (477 recorded breaks across 477 shifts).

## 3. Status Encodings

| Stored value | Meaning | Counts toward handover |
| --- | --- | --- |
| `OPEN` | Active register session or ongoing scheduled shift. | Yes |
| `CLOSED` | Completed register shift with finalized cash drawer count. | Yes |
| `RECONCILED` | Drawer balanced against tenders in `register_reconciliations`. | Yes |
| `VOIDED` | Cancelled transaction recorded in `receipt_voids` (122 chain-wide). | No |

## 4. Reporting Caveats

- Store s04 Z-reports cover 2026-08-01 through 2026-08-07 (14 records); August 8 midday handover executes while sessions remain open prior to nightly Z-reporting.
- Shift punches and assignments match 1:1 (477 records); any unpunched shift template breaks automated labor reporting.
- All timestamps reflect America/Los_Angeles; template bounds (05:30 to 13:00) must not be shifted to UTC during local reconciliation.
- Refunds (16 chain-wide totaling $72.00, average $4.50) are logged in `refunds` and excluded from `pos_s04_tickets`.