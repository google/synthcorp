# Store s07 Shift Handover Note

Midday operational summary for store `s07` as of simulation timestamp 2026-08-27 15:30:00 (operational window 2026-08-01 through 2026-08-27).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Operational checkpoint capturing AM session closure and PM shift intake through 15:30:00. |
| Register Session | Discrete cash drawer and terminal active period in `register_sessions` (network total: 492 rows). |
| Drawer Reconciliation | Variance balance between counted drawer cash (`cash_drawer_counts`) and expected tenders (`register_reconciliations`). |
| Z-Report Batch | End-of-shift register terminal closure report in `pos_s07_z_reports` (store cumulative: 52 reports). |

## 2. Bespoke Metrics & Formulas

- **Store s07 Average Ticket**: SUM(`pos_s07_tickets.gross_amount`) ÷ COUNT(`pos_s07_tickets.ticket_id`) = $25,312.84 ÷ 2,193 tickets = $11.54.
- **Store s07 Tender Average**: SUM(`pos_s07_tenders.amount`) ÷ COUNT(`pos_s07_tenders.tender_id`) = $26,905.46 ÷ 2,114 tenders = $12.73.
- **Store s07 Item Price Average**: SUM(`pos_s07_ticket_items.amount`) ÷ COUNT(`pos_s07_ticket_items.item_id`) = $26,037.80 ÷ 5,722 items = $4.55.
- **Cash Variance Exception Threshold**: ABS(`int_cash_variances.variance_amount`) > $0.00 flags manager review; enterprise net variance across 342 records is -$37.00 (avg -$0.11).

## 3. Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ACTIVE` | Operational register terminal currently open for transactions | Yes |
| `CLOSED` | Balanced session finalized with completed Z-report | No |
| `ZREL` | Reconciled member status verified in daily flash audit tables | Yes |
| `PENDING_RECON` | Terminal batch exported awaiting cash drawer audit count | No |

## 4. Operational & Reporting Caveats

- Store `s07` maintains exactly 52 Z-reports (`pos_s07_z_reports`) spanning 2026-08-01 to 2026-08-26; day 2026-08-27 mid-shift sessions remain unfinalized until close.
- 486 global reconciliations exist across 492 sessions; 6 midday open sessions across all operational stores are unreconciled at 15:30:00.
- All store shifts align to timezone `America/Los_Angeles`; shift templates range between 05:30 and 13:00.
- POS sync failures (`pos_sync_errors`, 11 rows enterprise-wide) must be excluded before matching drawer receipts to raw tickets.