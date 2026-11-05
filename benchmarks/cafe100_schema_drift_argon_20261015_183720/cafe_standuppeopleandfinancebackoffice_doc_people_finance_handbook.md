# People, Payroll & Finance Back-Office Handbook

Snapshot at `2026-08-01 03:00:00`: 14 active founding `employees` (hired `2026-07-25`), 6 `job_roles`, 32 `gl_accounts` across 4 `cost_centers`, and 1 Operating Account at Harbor Community Bank.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Founding Employee | One of 14 active rows in `employees` (`2026-07-25` cohort), mapped 1:1 in `employee_job_roles` (14 rows). |
| Bi-Weekly Pay Period | Active cycle in `pay_periods` (1 row) covering `2026-08-01` to `2026-08-14` (end date stored as `2026-08-14`). |
| Operating Account | Single bank account in `bank_accounts` (1 row) held at Harbor Community Bank. |
| Chart of Accounts | 32 `gl_accounts` mapped across 4 `cost_centers` (`budgets`: 1 row; `budget_lines`: 4 rows totaling $36,100.00, avg $9,025.00). |

## 2. Scorecard Metrics & Tip Formulas

- **Pro-Rata Tip Allocation** = `tip_pools.total_tips` × (employee daily hours from `time_punches` ÷ total daily hours of all on-shift employees WHERE `job_roles.tip_eligible = 1`), written to `tip_allocations`.
- **Net Pour Margin** (`daily_kpi_scorecard`) = (`daily_sales_summary.net_sales` − theoretical recipe cost from `recipes` and `recipe_components`) ÷ `daily_sales_summary.net_sales`.
- **Dial-in Wastage Allowance** (`daily_kpi_scorecard`) = SUM(`waste_log.quantity` × unit cost) for calibration throws ÷ daily beverage COGS; tracked alongside `grinder_calibrations`.
- **Shift Comp Ratio** (`daily_kpi_scorecard`) = `daily_labor_summary.total_labor_cost` ÷ `daily_sales_summary.net_sales`.

## 3. Role & Cost Center Encodings

| Stored value | Meaning | Counts toward tip pool (`tip_eligible`) |
| --- | --- | --- |
| `store manager` | Store Manager (`job_roles`) | No (`0`) |
| `assistant manager` | Assistant Manager (`job_roles`) | No (`0`) |
| `shift lead` | Shift Lead (`job_roles`) | Yes (`1`) |
| `barista` | Barista (`job_roles`) | Yes (`1`) |
| `roaster` | Roaster (`job_roles`) | No (`0`) |
| `porter` | Porter (`job_roles`) | No (`0`) |
| `counter` | In-store POS cost center (`cost_centers`) | N/A |
| `online` | Delivery/web cost center (`cost_centers`) | N/A |
| `catering` | B2B catering cost center (`cost_centers`) | N/A |
| `back office` | Admin/roastery overhead cost center (`cost_centers`) | N/A |

## 4. Reporting Caveats

- At `2026-08-01 03:00:00`, operational activity tables (`time_punches`, `payroll_runs`, `tip_pools`, `tip_allocations`, `journal_entries`, `bank_transactions`, `daily_kpi_scorecard`, `receipts`) have 0 rows.
- `shift_templates` (6 rows) store opening start times between `05:30` and `06:00`, while `shift_assignments` has 0 rows.
- Pre-opening liability and PO activity is already live: 60 `gift_card_transactions` ($2,150.00 total, $35.83 avg) and 2 `purchase_orders` ($1,111.80 total across 9 `purchase_order_lines`).