# Region 3 Weekly Performance Review - Week Ending 2026-08-21 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Sales Pacing | Run-rate sales volume evaluated from daily franchise submissions (`franchise_daily_sales_reports`). |
| Labor Target | Store labor hours tracked via `int_labor_hours` and aggregated in `agg_labor_store_day`. |
| Audit Compliance | Verification checklist records captured in `view_weekly_franchise_compliance_2026_08_21`. |
| ZREL | Zero-revenue loyalty event flag monitored via `member_zrel_count_2026_08_21`. |

## Bespoke Metric Formulas and Thresholds

- **Franchise Sales Pacing** = SUM(`gross_amount`) from `franchise_daily_sales_reports`; total $13,976.00 across 240 records, benchmark average $58.23.
- **District Labor Hours** = SUM(`hours`) from `int_labor_hours`; logged total of 5,508.00 hours across 88 records, benchmark average 62.59 hours.
- **Labor Productivity Rate** = SUM(`gross_amount`) ÷ SUM(`hours`) via `rpt_labor_productivity_weekly`; $14,208.00 total across 104 records ($136.62/hour).
- **Compliance Audit Pacing** = COUNT(`report_id`) from `view_weekly_franchise_compliance_2026_08_21`; full target is 240 records across 12 franchisees.

## Status Encodings

| Stored value | Meaning | Counts toward metrics |
| --- | --- | --- |
| `ZREL` | Zero-revenue loyalty ledger entry (`member_zrel_count_2026_08_21`, 1 row) | No |

## Reporting Caveats

- `store_audits`, `franchise_audits`, and `labor_targets` contain 0 rows; compliance audits rely strictly on `view_weekly_franchise_compliance_2026_08_21` (240 rows).
- Operational data terminates at simulation timestamp 2026-08-21 17:00:00; `franchise_daily_sales_reports` window closes at 2026-08-20 (240 rows).
- District analysis spans 6 districts, 26 stores (`stores`), and 12 franchise entities (`dim_franchisee`, `franchisees`).
- Register-level POS pacing from `fct_receipts` totals 16,752 records ($183,348.64 gross, $10.94 average ticket) spanning 2026-08-01 through 2026-08-20.