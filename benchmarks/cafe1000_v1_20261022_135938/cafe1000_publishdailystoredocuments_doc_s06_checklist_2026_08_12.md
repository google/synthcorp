# Store s06 Checklist & Operational Verification Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | POS end-of-day register settlement balancing drawer totals against terminal batches. |
| Sanitation Check | Routine sanitation verification record logged in `sanitation_checks` during open/close. |
| Cash Variance | Discrepancy between counted drawer cash and terminal tender totals in `int_cash_variances`. |
| Grinder Dial-In | Opening calibration recorded in `grinder_calibrations` prior to morning service. |

## 2. Metrics

- **Drawer Variance** = `actual_amount` − `expected_amount` from `cash_drawer_counts`. Network-wide cash variance totaled -$19.00 across 72 tracking records.
- **Store s06 Ticket Average** = SUM(`pos_s06_tickets.total_amount`) ÷ COUNT(`pos_s06_tickets.ticket_id`). Store s06 baseline is $10.04 across 915 tickets ($9,184.51 gross).
- **Tender Settlement Total** = SUM(`pos_s06_tenders.amount`). Store s06 settled 884 tenders totaling $9,729.99 against 2,134 line items ($9,473.80).
- **Grinder Setting Range** = `grind_setting` from `grinder_calibrations`; calibrated strictly between 16.0 and 38.0 across 194 operational checks.

## 3. Status Encodings

| Stored value | Meaning | Counts toward operational compliance |
| --- | --- | --- |
| `CLOSED` | Shift register reconciled and Z-report posted. | Yes |
| `OPEN` | Active register session or pending checklist routine. | No |
| `VARIANCE` | Drawer count discrepancy logged in `register_reconciliations`. | Yes |
| `PASSED` | Equipment temperature or sanitation check within limits. | Yes |

## 4. Reporting Caveats

- `pos_s06_z_reports` contains 22 settlement records covering 2026-08-01 through 2026-08-11; closing records for 2026-08-12 are unposted as of 15:30:00.
- Checklist routines must be queried directly from `sanitation_checks` (192 rows) and `temperature_readings` (768 rows); `store_tasks` and `store_task_completions` contain 0 rows.
- Store operating hours and shift timestamps for store s06 resolve exclusively under `America/Los_Angeles`.
- System-wide sync issues exist (`pos_sync_errors` = 5); verify terminal batches against `pos_export_batches` (88 rows) when auditing settlement discrepancies.