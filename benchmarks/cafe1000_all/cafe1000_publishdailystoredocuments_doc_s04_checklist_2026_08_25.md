# Store s04 Opening and Closing Checklist Reference

Operational parameters and register settlement verifications for Store s04 across the August 2026 logging window (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register settlement balancing tender totals in `pos_s04_z_reports` (48 rows). |
| Cash Drawer Count | Physical count entry logged at shift handover and close in `cash_drawer_counts`. |
| Dial-in Calibration | Morning grinder baseline adjustment recorded in `grinder_calibrations` (range 15.0–38.0). |
| Sanitation Check | Routine operational cleaning logged in `sanitation_checks` (400 records across network). |

## 2. Settlement Formulas and Metrics

- **Gross POS Sales** = SUM(`total_amount`) from `pos_s04_tickets`; Store s04 totaled $22,629.96 across 1,999 tickets (avg $11.32).
- **Settled Tender Revenue** = SUM(`amount`) from `pos_s04_tenders`; Store s04 grossed $23,928.44 across 1,914 tender transactions (avg $12.50).
- **Average Item Price** = SUM(`item_price`) / COUNT(`ticket_item_id`) from `pos_s04_ticket_items`; Store s04 benchmark is $4.53 (5,150 items, $23,305.30).
- **Cash Variance** = `counted_amount` − `expected_amount` from `int_cash_variances`; network mean is -$0.09 across 306 records.

## 3. Status Code Encodings

| Stored value | Meaning | Counts toward completion |
| --- | --- | --- |
| `ZREL` | Register release and settlement verified | Yes |
| `OPEN` | Shift or drawer session actively operating | No |
| `CLOSED` | Drawer closed pending final manager reconciliation | No |
| `RECONCILED` | Cash, card, and tender amounts verified with 0 variance | Yes |

## 4. Reporting Caveats

- Morning checklist tasks activate per `shift_templates` starting at 05:30; events logged earlier link to the prior date.
- `pos_s04_z_reports` covers 2026-08-01 through 2026-08-24 (48 reports, 2 per day); 2026-08-25 data remains unsettled at simulation timestamp 15:30:00.
- `store_tasks` and `ops_mart_task_compliance` have 0 rows; task auditing must query `sanitation_checks` and `register_reconciliations` (450 rows) directly.
- Tender counts (1,914 records) and ticket counts (1,999 records) diverge due to unfinalized split payments and drawer sessions.