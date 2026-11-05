# Store s07 Opening and Closing Checklist Reference

Operational checklist rules, register settlement verification, and sanitation routines for store s07 as of 2026-08-27 15:30:00.

## 1. Operational Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register settlement balancing record (`pos_s07_z_reports`). |
| Drawer Count | Cash drawer physical currency audit logged in `cash_drawer_counts`. |
| Sanitation Check | Food-contact surface cleaning routine recorded in `sanitation_checks`. |
| Dial-In Setting | Espresso grinder calibration logged in `grinder_calibrations` (range 15.0–38.0). |

## 2. Metric Formulas and Thresholds

- **Cash Variance** = `declared_amount` − `expected_amount` from `int_cash_variances`. Threshold: variance $\ne$ $0.00 flags an audit exception (network variance sum $-37.00 over 342 records).
- **Settlement Net Sales** = SUM(`pos_s07_tickets.gross_amount`) WHERE register session closed. Store s07 total is $25,312.84 across 2,193 tickets (average $11.54).
- **Tender Balancing Total** = SUM(`pos_s07_tenders.amount`). Store s07 captured $26,905.46 across 2,114 tenders (average $12.73).
- **Item Settlement Volume** = COUNT(`pos_s07_ticket_items.ticket_item_id`). Store s07 logged 5,722 items totaling $26,037.80.

## 3. Checklist and Settlement Status Codes

| Stored value | Meaning | Counts toward completion |
| --- | --- | --- |
| `COMPLETED` | Task or routine performed and verified by supervisor | Yes |
| `RECONCILED` | Register session closed with drawer count matched to tender batch | Yes |
| `DISCREPANT` | Drawer settlement closed with cash over/short variance | Yes |
| `PENDING` | Shift open, task or evening settlement unverified | No |

## 4. Reporting Caveats

- Store s07 generated 52 Z-reports between 2026-08-01 and 2026-08-26; 2026-08-27 closing settlement remains unfinalized at snapshot time 15:30:00.
- Opening checklists begin at 05:30 America/Los_Angeles per `shift_templates`; tasks timestamped prior to 05:30 assign to the prior operating day's night log.
- Network sanitation logs total 432 rows (2026-08-01 through 2026-08-27); do not infer s07 store compliance from aggregate view models when `pos_sync_errors` > 0.