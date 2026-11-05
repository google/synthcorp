# Store s07 Shift Handover Reference Note

Store s07 operational status as of 2026-08-14 15:30:00 (America/Los_Angeles): 1,095 tickets ($11,360.57 gross revenue), 2,618 ticket items ($11,702.30), 1,058 tenders ($12,148.52), and 26 Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Operational transfer occurring at 13:00 between morning (05:30) and afternoon coverage. |
| Register Session | Terminal shift record in `register_sessions` tied directly to `cash_drawer_counts`. |
| Z-Report | Shift-closing summary register report stored in `pos_s07_z_reports` (26 runs to date). |
| Drawer Reconciliation | Cash matching event recorded in `register_reconciliations` upon session handover. |

## 2. Bespoke Metric Formulas and Thresholds

- **Average Ticket Value** = `pos_s07_tickets.amount` ÷ `COUNT(pos_s07_tickets.ticket_id)`; store s07 baseline is $10.37 ($11,360.57 gross across 1,095 tickets).
- **Average Item Revenue** = `pos_s07_ticket_items.amount` ÷ `COUNT(pos_s07_ticket_items.item_id)`; store s07 baseline is $4.47 across 2,618 lines.
- **Average Tender Amount** = `pos_s07_tenders.amount` ÷ `COUNT(pos_s07_tenders.tender_id)`; store s07 baseline is $11.48 across 1,058 records.
- **Cash Drawer Imbalance** = `cash_drawer_counts.counted_amount` − `cash_drawer_counts.expected_amount`; flag for manager review if variance exceeds ±$5.00.

## 3. Register and Session Status Encodings

| Stored value | Meaning | Handover counts |
| --- | --- | --- |
| `OPEN` | Active midday terminal session currently processing guest tickets. | Yes |
| `RECONCILED` | Completed drawer session verified in `register_reconciliations`. | Yes |
| `Z_CLOSED` | Session finalized with daily end-of-day report generated. | No |
| `SUSPENDED` | Register temporarily paused during staff break or terminal reboot. | No |

## 4. Reporting Caveats

- `shift_templates` enforce morning starts at 05:30 and midday shift handover at 13:00; midday numbers evaluate through 15:30:00.
- `pos_s07_z_reports` contains 26 finalized runs covering 2026-08-01 through 2026-08-13; day 2026-08-14 is in-progress and lacks a Z-report.
- Raw ticket count (1,095) exceeds tender count (1,058) due to split payments, unfinalized counter tabs, and voided receipts.
- System-wide sync error tally (`pos_sync_errors` = 7) requires comparing raw POS tables (`pos_s07_tickets`) against unified mart tables (`int_receipts_unified`).