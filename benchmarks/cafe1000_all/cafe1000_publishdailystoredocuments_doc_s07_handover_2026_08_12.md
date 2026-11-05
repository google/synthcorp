# Store s07 Shift Handover & Operational Reference

Midday handover baseline for Store s07 as of simulation timestamp 2026-08-12 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| `pos_s07_tickets` | Transaction tickets recorded at Store s07 (933 records, $9,474.91 gross revenue). |
| `pos_s07_z_reports` | Register daily closing summary reports balancing drawer tenders (22 completed reports). |
| `shift_templates` | Standard scheduling bands covering morning opening (05:30) through handover (13:00). |
| `register_reconciliations` | Balancing audit records between physical drawer counts and terminal tenders (216 chain rows). |

## 2. Bespoke Metrics & Thresholds

- **Store s07 Average Ticket**: SUM(`gross_amount`) / COUNT(`ticket_id`) from `pos_s07_tickets`; current baseline is $10.16 on 933 tickets.
- **Store s07 Item Price Average**: SUM(`item_amount`) / COUNT(`item_id`) from `pos_s07_ticket_items`; current baseline is $4.44 across 2,198 items ($9,754.35 gross).
- **Store s07 Tender Average**: SUM(`tender_amount`) / COUNT(`tender_id`) from `pos_s07_tenders`; current baseline is $11.23 across 904 tender records ($10,148.12 gross).
- **Cash Drawer Variance**: `actual_cash` - `expected_cash` from `cash_drawer_counts`; monitored against chain baseline of -$0.26 per count (-$19.00 total across 72 rows in `int_cash_variances`).

## 3. Reporting Caveats

- Closed register reporting in `pos_s07_z_reports` spans 2026-08-01 to 2026-08-11; same-day transactions for 2026-08-12 remain in active midday sessions prior to Z-close.
- POS synchronization exceptions exist chain-wide in `pos_sync_errors` (5 rows); unprocessed register events do not reflect in downstream reporting until cleared.
- Shift coverage transitions between the 05:30 morning template and the 13:00 midday template; actual hours must be cross-referenced against `sched_time_clock` (663 rows) rather than scheduled templates.
- Store s07 is one of 20 operational store locations; all terminal event timestamps are local to America/Los_Angeles.