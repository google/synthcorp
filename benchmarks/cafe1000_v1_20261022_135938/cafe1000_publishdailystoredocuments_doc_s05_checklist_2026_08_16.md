# Store s05 Opening and Closing Checklist Reference

Operational checklist protocols, register settlement verification, and sanitation routines for store s05 as of 2026-08-16 15:30:00 (`America/Los_Angeles`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning prep routine completed before the 05:30 shift, verifying equipment and float. |
| Register Settlement | Balancing POS drawer tenders against final Z-reports logged in `pos_s05_z_reports`. |
| Sanitation Check | Food-contact and facility inspections logged in `sanitation_checks`. |
| Dial-in Calibration | Burr grinder adjustment recorded in `grinder_calibrations` prior to service. |

## 2. Bespoke Metrics & Thresholds

- **Cash Variance** = `actual_amount` − `expected_amount` from `register_reconciliations`; flag when variance != $0.00 (system across stores logged 144 records at $-6.00 total).
- **Grinder Calibration Threshold** = `calibration_setting` from `grinder_calibrations`; must sit within range 16.0 to 38.0.
- **Tender-to-Z Settlement Match** = SUM(`tender_amount`) from `pos_s05_tenders` − SUM(`total_amount`) from `pos_s05_z_reports`; target is 0 variance across 30 Z-reports.
- **Sanitation Compliance Target** = COUNT(`check_id`) from `sanitation_checks`; store window target is 16 completed checks per half-month cycle.

## 3. Status Encodings

| Stored value | Meaning | Settled in Audit |
| --- | --- | --- |
| `BALANCED` | Register drawer matches ticket tender total exactly. | Yes |
| `OVER` | Cash drawer count exceeds POS tender ledger. | Yes |
| `SHORT` | Cash drawer count is below POS tender ledger. | Yes |
| `PASSED` | Sanitation check passes health inspection baseline. | Yes |

## 4. Reporting Caveats

- Operational task tables `store_tasks` and `store_task_completions` contain 0 rows; task verification must join `register_reconciliations` (288 rows) and `sanitation_checks` (256 rows).
- Store s05 has 30 Z-reports covering 1,259 tickets ($13,159.56 gross) and 1,214 tenders ($13,891.55 gross) from 2026-08-01 through 2026-08-15; 2026-08-16 settlement remains open until close.
- Grinder calibrations have 258 entries system-wide; missing daily calibrations must be audited before shift start 05:30.
- POS s05 tender totals exceed net ticket sales due to payment processing overages and recorded tips.