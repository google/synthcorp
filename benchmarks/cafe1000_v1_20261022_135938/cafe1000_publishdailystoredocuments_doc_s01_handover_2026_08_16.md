# Store s01 Shift Handover Reference

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | POS terminal operational window tracked in `register_sessions` (288 enterprise rows). |
| Midday Handover | Shift changeover between morning (earliest template 05:30) and afternoon (13:00) coverage. |
| Cash Variance | Discrepancy between physical drawer counts and tendered amounts in `int_cash_variances`. |
| Z-Report | Final daily register settlement record logged in `pos_s01_z_reports` (45 rows through 2026-08-15). |

## Metrics and Thresholds

- **Average Ticket Value** = SUM(`pos_s01_tickets.amount`) ÷ COUNT(`pos_s01_tickets`); baseline is $10.58 ($20,449.93 gross across 1,933 records).
- **Basket Line Rate** = COUNT(`pos_s01_ticket_items`) ÷ COUNT(`pos_s01_tickets`); baseline is 2.42 lines/ticket (4,686 rows, $21,043.40 gross).
- **Staffing Coverage** = COUNT(`time_punches`) ÷ COUNT(`shift_assignments`); nominal 1.00 (975 completed punches against 975 scheduled assignments).
- **Cash Discrepancy Tolerance** = `bb_tbl_drawer_count.amount` − tenders; net variance threshold is $0.00 (system logged -$6.00 across 144 rows in `int_cash_variances`).

## Status Encodings

| Stored Value | Meaning | Counts Toward Active Shift |
| --- | --- | --- |
| `ACTIVE_L2` | Active lane session open for ordering and cash handling | Yes |
| `CLOSED` | Completed session with count committed to `cash_drawer_counts` | No |
| `ZREL` | Register session balanced and released to daily reporting | No |
| `SYNC_ERR` | Terminal batch communication drop (7 records in `pos_sync_errors`) | No |

## Operational Caveats

- `pos_s01_z_reports` only contains data through 2026-08-15; midday 2026-08-16 handover figures remain uncommitted until evening close.
- Store tenders in `pos_s01_tenders` ($21,849.27 across 1,877 records) exceed ticket totals ($20,449.93) due to processed tip lines.
- Shift templates transition strictly between 05:30 and 13:00; mid-shift relief punches spanning 13:00 bridge two template windows.
- Any unresolved terminal faults in `pos_sync_errors` (7 system-wide) stall shift rollups into `daily_sales_summary`.