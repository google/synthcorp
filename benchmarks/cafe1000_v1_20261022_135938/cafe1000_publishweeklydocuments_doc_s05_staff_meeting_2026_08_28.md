# Store s05 Staff Meeting Minutes - Week Ending 2026-08-28 18:00:00

Operational review covering store s05 shift allocations, espresso calibration, waste logs, and scheduling for the period ending 2026-08-28 18:00:00 (`America/Los_Angeles`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Dial-in Shot | Espresso calibration pull recorded in `grinder_calibrations` to tune shot runtime. |
| Waste Log | Operational log entry in `waste_log` tracking discarded coffee, dairy, or food. |
| Shift Allocation | Scheduled staffing block created from 9 defined `shift_templates` (05:30 to 13:00 starts). |
| Z-Report Session | End-of-day register closure record in `pos_s05_z_reports` (54 runs through 2026-08-27). |

## 2. Metric Formulas & Operational Thresholds

- **Shot Extraction Runtime**: Read from `grinder_calibrations.duration_seconds`; must remain within 15.0s to 38.0s (based on 450 system calibration logs).
- **Store Average Ticket**: SUM(`pos_s05_tickets.amount`) ÷ COUNT(`pos_s05_tickets.ticket_id`); s05 target achieved is $11.75 ($27,288.69 across 2,322 tickets).
- **Item Sales Unit Rate**: SUM(`pos_s05_ticket_items.price`) ÷ COUNT(`pos_s05_ticket_items.item_id`); s05 average is $4.57 ($28,039.65 across 6,140 items).
- **Shift Comp Ratio**: SUM(`comp_amount`) ÷ SUM(`gross_sales`) evaluated via `rpt_shift_comp_ratio_daily` ($4,560.33 across 176 network records).

## 3. Status and Category Encodings

| Stored Value | Meaning | Counts Toward Waste / Labor |
| --- | --- | --- |
| `ZREL` | Zero-price loyalty promotional reward issuance | No (comped beverage) |
| `WASTE` | Discarded inventory item logged in `waste_log` | Yes (counted in shrinkage) |
| `ASSIGNED` | Scheduled roster assignment in `shift_assignments` (1,682 total) | Yes (scheduled hours) |
| `PUNCHED` | Executed work interval captured in `time_punches` (1,682 total) | Yes (actual labor) |

## 4. Reporting Caveats

- POS s05 operational logs account for 2,322 tickets, 6,140 items, and 2,248 tenders ($28,991.36) through 2026-08-27; activity on 2026-08-28 after 17:00:00 is unposted.
- Register closures in `pos_s05_z_reports` total 54 sessions; reconcile against 504 company-wide reconciliations before finalizing shift variances.
- Historical waste cost rollup `rpt_waste_cost_weekly` contains 6 records ending 2026-08-15; discards after this date exist only in raw `waste_log` (92 records).
- All store s05 operations operate on `America/Los_Angeles` standard time; do not join UTC timestamps without local conversion.