# Store s04 Shift Handover Reference Note

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Operational terminal interval tracked in `register_sessions`. |
| Z-Report | POS terminal end-of-day balance record in `pos_s04_z_reports`. |
| Tender Record | Settled payment transaction line recorded in `pos_s04_tenders`. |
| Midday Coverage | Shift block executed under `shift_templates` (05:30 to 13:00 window). |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Size** = SUM(`pos_s04_tickets.total_amount`) ÷ COUNT(`ticket_id`). Current store baseline is $10.08 across 161 tickets ($1,622.17 total).
- **Tender-to-Sales Variance** = SUM(`pos_s04_tenders.amount`) − SUM(`pos_s04_tickets.total_amount`). Evaluates $1,719.28 settled tender across 150 rows against $1,622.17 ticket revenue.
- **Item Attach Rate** = COUNT(`pos_s04_ticket_items.item_id`) ÷ COUNT(`pos_s04_tickets.ticket_id`). Store s04 target runs at 2.39 items/ticket (384 items over 161 tickets, averaging $4.35 per item).
- **Staffing Coverage Ratio** = COUNT(`sched_time_clock`) ÷ COUNT(`sched_shifts`). Full compliance requires 1.0 (122 actual clock punches to 122 scheduled shifts).

## 3. Register & Session Encodings

| Stored value | Meaning | Counts toward handover |
| --- | --- | --- |
| `OPEN` | Terminal drawer active during 15:30:00 midday trade. | Yes |
| `CLOSED` | Terminal reconciled with completed `pos_s04_z_reports` row. | Yes |
| `SYNC_ERROR` | Terminal communication failure logged in `pos_sync_errors`. | No |

## 4. Reporting Caveats

- `pos_s04_z_reports` contains 4 closed records spanning 2026-08-01 to 2026-08-02; 2026-08-03 sessions remain open as of 15:30:00.
- `pos_s04_tenders` reports 150 transactions against 161 tickets due to grouped tenders or voids.
- All shift assignments and time punches operate strictly on `America/Los_Angeles` local time.
- Verify resolution of 2 unposted terminal batches in `pos_sync_errors` prior to finalizing daily register reconciliations.