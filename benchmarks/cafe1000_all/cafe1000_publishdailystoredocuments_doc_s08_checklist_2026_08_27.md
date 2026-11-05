# Store s08 Operational Checklist & Settlement Reference

Store s08 operates in `America/Los_Angeles` with daily opening shifts starting at 05:30. Operational verifications cover morning prep, register reconciliations, and sanitation routines.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Verification | Mandatory pre-opening task set verifying equipment temperatures and grinder calibration (range 15.0–38.0). |
| Register Settlement | Daily terminal closure producing `pos_s08_z_reports` (52 records between 2026-08-01 and 2026-08-26). |
| Cash Reconciliation | Balancing physical cash drawer counts against system tender balances in `register_reconciliations`. |
| Sanitation Check | Daily hygiene routine logged to `sanitation_checks` (432 entries network-wide). |

## 2. Metrics and Thresholds

- **Cash Variance** = `actual_amount` − `expected_amount` from `cash_drawer_counts` and `register_reconciliations`. Evaluated to ±$0.00; network total is $-37.00 across 342 rows (avg $-0.11).
- **Register Tender Settlement** = SUM(`amount`) from `pos_s08_tenders`. Store s08 settled $27,526.70 across 2,197 records.
- **Ticket Item Settlement** = SUM(`price`) from `pos_s08_ticket_items`. Store s08 grossed $26,583.10 across 5,872 items.
- **Sanitation Compliance Ratio** = COUNT(`sanitation_checks` where `status = 'PASSED'`) ÷ COUNT(`check_id`). Target is 1.00 daily per store.

## 3. Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `CLOSED` | Shift ended; cash drawer verified and Z-report finalized (52 sessions in `pos_s08_z_reports`). | Yes |
| `OPEN` | Terminal actively transacting; drawer settlement pending. | No |
| `PASSED` | Sanitation or equipment check within compliant parameters. | Yes |
| `FAILED` | Check failed; triggers incident logging and corrective re-test. | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task verification must be audited using `sanitation_checks` (432 rows), `pos_s08_z_reports` (52 rows), and `temperature_readings` (1,729 rows).
- Store s08 recorded 2,273 tickets ($25,821.12) against 2,197 tenders ($27,526.70); the $1,705.58 differential stems from pre-settlement tips and split tenders.
- The 52 Z-reports in `pos_s08_z_reports` terminate on 2026-08-26; activity on simulation date 2026-08-27 15:30:00 remains unsettled.
- Across all locations, `register_reconciliations` has 486 rows against 492 `register_sessions`, leaving 6 network sessions unreconciled.