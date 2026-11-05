# Store s03 Operational Checklist & Settlement Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning routine executed prior to 05:30 shift start; verifies drawer float, temperatures, and grinder calibration. |
| Closing Checklist | End-of-day sequence validating sanitation routines, refrigeration temperatures, and register closing. |
| Z-Report | Final end-of-day register settlement record (`pos_s03_z_reports`); 24 records generated between 2026-08-01 and 2026-08-12. |
| Drawer Reconciliation | Settlement comparison of physical drawer counts in `cash_drawer_counts` against POS totals in `register_reconciliations`. |

## 2. Metrics and Formulas

- **Drawer Cash Variance** = SUM(`counted_cash`) − SUM(`expected_cash`) from `cash_drawer_counts` and `register_reconciliations`; tolerance threshold is $0.00.
- **Tender Settlement Average** = SUM(`amount`) / COUNT(`tender_id`) from `pos_s03_tenders`; store s03 standard is $11.40 ($10,661.35 gross across 935 tenders).
- **Ticket Value Baseline** = SUM(`total_amount`) / COUNT(`ticket_id`) from `pos_s03_tickets`; store s03 target is $10.33 ($10,061.12 across 974 tickets).
- **Sanitation Log Compliance** = COUNT(`sanitation_checks`) logged per day; chain records show 208 checks between 2026-08-01 and 2026-08-13.

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `CLOSED` | Register session closed with verified count and Z-report. | Yes |
| `OPEN` | Active trading register session; not yet balanced. | No |
| `VERIFIED` | Sanitation or temperature check validated within parameters. | Yes |
| `DISCREPANT` | Drawer settlement shows variance against POS terminal totals. | Yes |

## 4. Reporting Caveats

- `pos_s03_z_reports` contains exactly 24 records for 2026-08-01 through 2026-08-12, reflecting two balanced register sessions per trading day.
- `store_tasks` and `store_task_completions` currently contain 0 rows; checklist audit queries must join `sanitation_checks` and `register_reconciliations` directly.
- Tender counts (935 rows in `pos_s03_tenders`) do not match ticket counts (974 rows in `pos_s03_tickets`) due to split payments and non-tendered receipt transactions.
- Operational shift templates range from 05:30 to 13:00; timestamps falling outside scheduled windows indicate delayed close submission.