# Region 3 Weekly Performance Review - Week Ending 2026-08-14 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Sales Pacing | Cumulative gross sales pacing vs allocated budget across operational store units. |
| District Labor Target | Shift punch variance evaluating worked labor hours against scheduled shifts across 6 districts. |
| Audit Compliance | Rate of passing facility sanitation checks and resolved health inspection findings. |
| Flash Summary | Store-day sales records compiled in `view_daily_sales_flash_summary_2026_08_14` (8 rows). |

## Metric Formulas and Thresholds

- **Sales Pacing %** = (SUM(`fct_receipts.net_amount`) ÷ SUM(`budget_lines.amount`)) × 100; evaluates store revenue pacing against the $40,000.00 total budget allocation (4 budget lines).
- **District Labor Variance** = (SUM(`fct_time_punches.duration_hours`) − SUM(`stg_sched_shifts.duration_hours`)); evaluated across 374 time punches, flagging variance exceeding ±5.0%.
- **Sanitation Compliance Rate** = (COUNT(`sanitation_checks.check_id` WHERE `result = 'PASS'`) ÷ 224) × 100; evaluated across 224 sanitation checks with a passing threshold of 95.0%.
- **Franchise Sales Run-Rate** = SUM(`franchise_daily_sales_reports.gross_sales`) ÷ 156; tracks pacing across 156 daily reports against the $58.13 average ticket benchmark.

## Status Encodings

| Stored value | Meaning | Evaluated in review |
| --- | --- | --- |
| `COMPLETED` | Settled transaction in `fct_receipts` (4,565 rows, $53,131.26). | Yes |
| `VOID` | Cancelled ticket line in `receipt_voids` (210 rows). | No |
| `REFUNDED` | Customer return in `refunds` (24 rows, $104.00 gross value). | Deducted |
| `FLAGGED` | Open finding from the 2026-08-10 health inspection (3 findings). | Yes |

## Reporting Caveats

- Exactly 1 health inspection occurred on 2026-08-10 10:00:00, logging 3 inspection findings on 2026-08-11; compliance metrics reflect this single event.
- Franchise compliance pacing draws from `view_weekly_franchise_compliance_2026_08_14` containing exactly 156 rows through 2026-08-13.
- POS sync failures recorded in `pos_sync_errors` (7 rows) exclude un-synced register tickets from `rpt_daily_sales_by_store` (48 rows).
- Database snapshot timestamp is 2026-08-14 17:00:00; review numbers exclude the final hour (17:00:00–18:00:00) pending register reconciliation.