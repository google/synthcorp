# Store s04 Opening and Closing Checklist Reference

Operational audit rules for Store s04 checklist workflows, cash settlements, and sanitation tracking based on the 2026-08-01 to 2026-08-11 operational window.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register settlement printout stored in `pos_s04_z_reports`. |
| Drawer Count | Physical count entry logged in `cash_drawer_counts` at open and close. |
| Sanitation Check | Daily facility hygiene log stored in `sanitation_checks` (176 total network rows). |
| Shift Template | Standard scheduled shift pattern; Store s04 uses open/close templates between 05:30 and 13:00. |

## 2. Bespoke Metric Formulas

- **Cash Over/Short**: `closing_cash_amount` − (`opening_cash_amount` + `cash_sales_amount` − `cash_refunds_amount`) from `register_reconciliations`. Flagged if variance ≠ $0.00 (network `int_cash_variances` records $-20.00 across 54 rows).
- **Z-Report Settlement Balance**: SUM(`tender_amount`) from `pos_s04_tenders` − SUM(`reported_sales`) from `pos_s04_z_reports`. Threshold is strictly $0.00 discrepancy.
- **Sanitation Log Compliance**: Count of logged checklist events per day in `sanitation_checks` for Store s04. Minimum operational threshold is 1 check per operating daypart.

## 3. Operational Status Encodings

| Stored value | Meaning | Checklist Complete |
| --- | --- | --- |
| `COMPLETED` | Task or reconciliation executed and verified against register logs. | Yes |
| `PENDING` | Shift open or midday check initiated but missing manager sign-off. | No |
| `FLAGGED` | Cash drawer discrepancy or missing temperature/sanitation reading. | No |
| `EXEMPT` | Task waived due to emergency closure or scheduled maintenance. | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task verification queries must join directly against `pos_s04_z_reports` (20 rows) and `register_reconciliations` (198 network rows).
- Store s04 logged 864 tickets ($8,808.18 gross), 2,050 ticket items ($9,065.45 gross), and 818 tenders ($9,248.11 gross) between 2026-08-01 and 2026-08-10.
- All Store s04 opening procedures begin at 05:30 under `America/Los_Angeles` timezone alignment.
- Tender settlements exceed net tickets due to tip adjustments and multi-tender splits; evaluate cash drawer settlement against `pos_s04_tenders`, not ticket net totals.