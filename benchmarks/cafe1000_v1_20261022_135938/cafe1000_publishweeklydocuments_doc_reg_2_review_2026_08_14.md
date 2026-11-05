# Region 2 Weekly Performance Review - Week Ending 2026-08-14 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Sales Pacing | Net POS sales run-rate derived from `receipts` and `pos_z_reports` relative to weekly operational budget. |
| District Labor Target | Scheduled labor hours evaluated against punch records in `fct_time_punches` and `stg_sched_time_clock`. |
| Audit Compliance | Operational and food safety execution monitored via `sanitation_checks` and `view_weekly_franchise_compliance_2026_08_14`. |
| Franchise Sales Report | Daily sales filing from franchise operators recorded in `franchise_daily_sales_reports`. |

## Bespoke Metric Formulas and Thresholds

- **Sales Pacing Ratio** = SUM(`receipts.gross_amount` [or total paid]) ÷ store sales target; Region 2 POS revenue tracked across 10,627 receipts ($110,721.55 total).
- **Labor Variance Pacing** = SUM(`int_labor_hours.hours`) − scheduled shift hours; baseline cost benchmark is SUM(`int_labor_cost.cost`) ($53,501.00 across 48 rows).
- **Sanitation Audit Completion** = COUNT(`sanitation_checks.check_id`) completed ÷ target checks; threshold is 100% (224 checks executed across 20 stores).
- **Franchise Sales Compliance** = COUNT(`franchise_daily_sales_reports`) filed; target is 156 reports ($9,068.00 gross revenue logged through 2026-08-13).

## Status Encodings

| Stored value | Meaning | Counts toward review |
| --- | --- | --- |
| `COMPLETED` | Successfully settled ticket or closed session in `register_sessions` (252 sessions). | Yes |
| `ZREL` | Valid active member status checked via `view_member_zrel_count_2026_08_14`. | Yes |
| `VOID` | Cancelled line or register transaction (`receipt_voids` count = 210). | No |
| `REFUND` | Returned item or reversed order (`refunds` count = 24, grossing $104.00). | No |

## Reporting Caveats

- `franchise_daily_sales_reports` (156 rows, $9,068.00) run 2026-08-01 through 2026-08-13; transactions for 2026-08-14 remain unposted.
- Regulatory audit metrics incorporate exactly 1 health inspection (2026-08-10 10:00:00) with 3 inspection findings logged on 2026-08-11.
- Time clock evaluations rely on 374 punches in `stg_sched_time_clock` across 20 store locations.
- Weekly inventory audit figures derive strictly from `view_weekly_inventory_variance_2026_08_14` (16 rows).