# Store s07 Opening and Closing Operational Reference

Operational logging reference for store s07 across opening procedures, register settlement, and sanitation routines.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Verifies initial safe float, equipment calibration, and baseline log in `temperature_readings`. |
| Register Settlement | Balancing POS drawer tenders against `cardproc_batches` and generating end-of-day `pos_s07_z_reports`. |
| Sanitation Check | Routine facility surface, line, and cold-holding compliance record in `sanitation_checks`. |
| Grinder Calibration | Target grind size adjustment between 18.0 and 38.0 microns recorded in `grinder_calibrations`. |

## 2. Bespoke Metrics & Formulas

- **Register Cash Variance** = SUM(`cash_drawer_counts.counted_amount`) − SUM(`cash_drawer_counts.expected_amount`) per register session; discrepancy > $5.00 triggers audit.
- **Grinder Calibration Range** = Metric tracked via `grinder_calibrations.setting_value`; must remain within [18.0, 38.0].
- **Shift Tip Pool Total** = SUM(`tip_pools.amount`) across operational shifts; enterprise logged $7,222.40 across 48 records.
- **Store s07 Average Ticket** = SUM(`pos_s07_tickets.total_amount`) ÷ COUNT(`pos_s07_tickets.ticket_id`); evaluates to $9.01 ($3,828.00 across 425 tickets).

## 3. Register & Checklist Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `pos_s07_z_reports` | Final closed register batch report (10 rows for s07, 2026-08-01 to 2026-08-05). | Yes |
| `pos_s07_tenders` | Processed payment record (412 rows totaling $4,117.45). | Yes |
| `sanitation_checks` | Completed sanitation verification (96 total network logs, 2026-08-01 to 2026-08-06). | Yes |
| `temperature_readings` | Refrigeration and storage temp check (384 enterprise records). | Yes |

## 4. Reporting Caveats

- `store_tasks`, `store_task_completions`, and `store_openings` currently contain 0 rows; task audits must be joined through physical operational logs (`sanitation_checks`, `temperature_readings`).
- Store s07 raw POS tables (`pos_s07_tickets`, `pos_s07_ticket_items`, `pos_s07_tenders`) span 2026-08-01 through 2026-08-05; 2026-08-06 live intraday trades reside only in unpartitioned `receipts`.
- Timecard verifications require reconciling `time_punches` against `sched_time_clock` (294 rows) and `sched_breaks` (294 rows).