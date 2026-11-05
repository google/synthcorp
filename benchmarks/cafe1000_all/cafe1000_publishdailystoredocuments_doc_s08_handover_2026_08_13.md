# Store s08 Shift Handover Reference

Operational state as of 2026-08-13 15:30:00 for store s08.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Terminal open-to-close drawer lifecycle in `register_sessions` (234 chain-wide). |
| Z-Report | End-of-day register balancing record logged in `pos_s08_z_reports` (24 total). |
| Shift Template | Base scheduling model in `shift_templates` (9 templates, bounds 05:30 to 13:00). |
| Midday Handover | Operational coverage transition between opening shift and afternoon coverage at 13:00. |

## Metrics & Thresholds

- **Average Ticket** = SUM(`pos_s08_tickets.amount`) ÷ COUNT(`pos_s08_tickets.ticket_id`); s08 baseline is $10.10 across 1,060 tickets ($10,708.88 gross).
- **Items Per Ticket** = COUNT(`pos_s08_ticket_items.ticket_item_id`) ÷ COUNT(`pos_s08_tickets.ticket_id`); s08 baseline is 2.36 (2,498 items, $11,050.15 gross).
- **Average Tender Amount** = SUM(`pos_s08_tenders.amount`) ÷ COUNT(`pos_s08_tenders.tender_id`); s08 baseline is $11.16 across 1,025 tenders ($11,443.02 gross).
- **Cash Discrepancy Threshold** = `cash_drawer_counts.actual_cash` − `cash_drawer_counts.expected_cash`; network logged 90 variances in `int_cash_variances` totaling -$11.00 (mean -$0.12).

## Staffing & Register Coverage

| Entity / Dimension | Stored Count | Operational Window / Ground-Truth Scope |
| --- | --- | --- |
| Chain Terminal Fleet | 18 | Active devices in `registers` and `pos_terminal_configs` |
| Shift Punches & Breaks | 791 | Synced records across `time_punches` and `break_records` |
| Shift Template Bounds | 9 | Earliest start 05:30, latest start 13:00 (`shift_templates`) |
| Store s08 Z-Reports | 24 | Complete closeouts from 2026-08-01 through 2026-08-12 |

## Reporting Caveats

- `pos_s08_z_reports` covers up to 2026-08-12; midday sessions for 2026-08-13 remain unclosed at 15:30:00.
- `pos_s08_tickets` (1,060) exceeds `pos_s08_tenders` (1,025); inner joins on tender tables exclude 35 unpaid or open tickets.
- Staged scheduling (`stg_sched_shifts`) spans 309 records (2026-08-08 to 2026-08-12); labor queries across full operational dates require `time_punches` (791 rows).
- Midday safety checks (`view_food_safety_log_summary_2026_08_13`) report 0 records completed as of 15:30:00.