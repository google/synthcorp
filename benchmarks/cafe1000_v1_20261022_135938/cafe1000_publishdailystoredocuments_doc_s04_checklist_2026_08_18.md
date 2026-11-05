# Store s04 Opening and Closing Checklist Operational Reference

Operational logging and settlement verification rules for Store s04 through simulation timestamp 2026-08-18 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Dial-In | Morning espresso calibration verified against `grinder_calibrations` prior to 05:30 opening shift. |
| Z-Report | Final end-of-day register closing report stored in `pos_s04_z_reports` (34 batches recorded, 2026-08-01 to 2026-08-17). |
| Drawer Reconciliation | Variance balance between counted drawer currency in `cash_drawer_counts` and system POS tenders in `register_reconciliations`. |
| Sanitation Check | Food-contact and facility health checks logged in `sanitation_checks` during morning prep and night close routines. |

## 2. Metric Formulas and Operational Thresholds

- **Cash Over/Short** = `actual_amount` − `expected_amount` read from `register_reconciliations`. Any non-zero variance requires immediate manager sign-off (network aggregate reflects $-21.00 across 180 `int_cash_variances` records).
- **Register Settlement Balance** = SUM(`pos_s04_tenders.amount`) − SUM(`pos_s04_z_reports.gross_sales`). Store s04 cumulative tenders equal $16,176.39 across 1,367 transactions.
- **Grinder Calibration Threshold** = `calibration_setting` from `grinder_calibrations` must sit strictly within the allowed range of 15.0 to 38.0.
- **Sanitation Daily Log Requirement** = COUNT(`sanitation_checks.check_id`) per store per day must equal 2 (one opening, one closing; chain logged 288 checks total across 18 operating days).

## 3. Status and Settlement Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `BALANCED` | Register cash matches expected tender amounts with $0.00 discrepancy. | Yes |
| `VARIANCE_REVIEW` | Discrepancy logged; drawer count retained for financial auditing. | Yes |
| `UNRECONCILED` | Register closed without manual count verification in `cash_drawer_counts`. | No |
| `PASS` | Sanitation check passes temperature and cleanliness guidelines. | N/A |

## 4. Reporting Caveats

- Tables `store_tasks` and `store_task_completions` contain 0 rows; task verification queries must derive compliance directly from `sanitation_checks` and `register_reconciliations`.
- Store s04 totals exactly 34 `pos_s04_z_reports` rows across 17 days (2026-08-01 to 2026-08-17), reflecting exactly two closing Z-reports per day.
- Tender settlements in `pos_s04_tenders` ($16,176.39) exceed base line revenue in `pos_s04_tickets` ($15,318.95 across 1,434 tickets) due to tip line allocations and applied sales tax.
- As of 2026-08-18 15:30:00, evening checklist execution and closing Z-reports for 2026-08-18 remain in progress.