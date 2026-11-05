# Store s08 Shift Handover Reference Note

Operational snapshot and shift transition rules for Store s08 as of 2026-08-10 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Discrete terminal operating window in `register_sessions`; opens at shift start, closes at handover. |
| Z-Report | Final end-of-day register batch tally in `pos_s08_z_reports` (18 cumulative runs through 2026-08-09). |
| Cash Drawer Count | Midday physical count in `cash_drawer_counts` matched to expected register cash. |
| Shift Coverage | Ratio of active clock-ins in `sched_time_clock` against assigned roster in `shift_assignments`. |

## 2. Bespoke Metrics & Thresholds

- **Cash Over/Short Variance** = `counted_amount` − `expected_amount` from `cash_drawer_counts` join `register_reconciliations`. Absolute variance exceeding $5.00 requires audit flag.
- **Store Average Ticket** = SUM(`pos_s08_tickets.gross_amount`) ÷ COUNT(`pos_s08_tickets.ticket_id`). Store s08 baseline: $9.58 (802 tickets, $7,685.78 gross).
- **Tender Realization Rate** = SUM(`pos_s08_tenders.tender_amount`) ÷ SUM(`pos_s08_tickets.gross_amount`). Store s08 tender volume is 776 rows ($8,203.15).
- **Grinder Calibration Threshold** = `calibration_value` recorded in `grinder_calibrations`. Dial-in must remain within 16.0 to 38.0.

## 3. Session & Drawer Status Encodings

| Stored value | Meaning | Counts as Balanced |
| --- | --- | --- |
| `OPEN` | Active register session in progress; uncounted drawer. | No |
| `CLOSED` | Drawer count completed; awaiting manager sign-off. | No |
| `RECONCILED` | `counted_amount` matches `expected_amount` within ±$5.00. | Yes |
| `FLAGGED` | Cash discrepancy outside threshold or unauthorized override. | No |

## 4. Reporting Caveats

- `pos_s08_tickets` (802 rows) and `pos_s08_z_reports` (18 rows) cover closed sessions through 2026-08-09; midday transactions on 2026-08-10 remain uncommitted until export batch processing.
- Shift templates range between 05:30 and 13:00; midday changeover at 15:30 operates on afternoon crossover schedules from `shift_assignments` (596 records chain-wide).
- Food safety logs and grinder audits execute midday; calibrations outside 16.0–38.0 invalidate the shift sanitation check.
- Online orders via delivery partners (`dd_orders` and `ue_orders`) route directly to the store aggregator and do not appear in `pos_s08_tenders`.