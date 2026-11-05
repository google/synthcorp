# Store s01 Shift Handover Reference

Operational state for store `s01` as of simulation timestamp `2026-08-24 15:30:00` (`America/Los_Angeles`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS login window in `register_sessions` tied to a terminal in `registers`. |
| Midday Handover | Shift cut at 15:30:00 transferring register custody from morning (`05:30` template) to evening crew. |
| Drawer Count | Physical cash audit recorded in `cash_drawer_counts` prior to reconciliation. |
| Z-Report | Final end-of-day register batch close in `pos_s01_z_reports` (69 historic rows). |

## 2. Metric Formulas and Thresholds

- **Cash Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`; threshold is zero variance, ABS > $5.00 triggers incident review.
- **Midday Coverage Ratio** = COUNT(`time_punches.punch_id` active at 15:30:00) ÷ COUNT(`shift_assignments.shift_id` scheduled); floor threshold is ≥ 1.0.
- **Void Ticket Rate** = COUNT(`receipt_voids.void_id`) ÷ COUNT(`pos_s01_tickets.ticket_id`); target threshold is < 0.02.
- **Tender-to-Sales Ratio** = SUM(`pos_s01_tenders.amount`) ÷ SUM(`pos_s01_tickets.total_amount`); expected value is exactly 1.00.

## 3. Status Encodings

| Stored value | Meaning | Counts toward active floor / revenue |
| --- | --- | --- |
| `OPEN` | Register session active for sales in `register_sessions`. | Yes |
| `CLOSED` | Session closed, pending final drawer reconciliation. | No |
| `RECONCILED` | Balanced register session in `register_reconciliations`. | Yes (revenue only) |
| `PUNCHED_IN` | Staff member clocked in on `time_punches`. | Yes (coverage) |
| `ON_BREAK` | Active meal/rest window recorded in `break_records`. | No (coverage) |

## 4. Reporting Caveats

- Historical store `s01` tickets reside in `pos_s01_tickets` (2,989 tickets, $33,944.89 gross); live midday tickets for 2026-08-24 remain in unbatched session buffers.
- `pos_s01_z_reports` records closed sessions through 2026-08-23; midday handovers do not write Z-reports and must be queried from `register_sessions`.
- Scheduled shift templates run `05:30` to `13:00` for morning coverage; mid-shift relief punches span between 13:00 and 15:30.
- `view_food_safety_log_summary_2026_08_24` contains 1 completed sanitation log for the morning shift.