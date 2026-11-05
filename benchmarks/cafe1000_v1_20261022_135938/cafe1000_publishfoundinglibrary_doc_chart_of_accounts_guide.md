# Chart of Accounts Guide

## 1. Terminology

| Term | Definition |
| --- | --- |
| GL Account | Natural account classification code across the 32 rows in `gl_accounts`. |
| Cost Center | Operational expense attribution segment mapped across 4 rows in `cost_centers`. |
| Royalty Entry | Accrued fee receivable from 12 `franchisees` tied to `franchise_agreements`. |
| Wastage Offset | COGS contra-entry crediting raw materials inventory for logged spoilage. |

## 2. Bespoke Metrics & Valuation Formulas

- **Budget Allocation** = SUM(`amount`) from `budget_lines`; reads exactly $40,000.00 across 4 lines ($10,000.00 average) for 1 entry in `budgets`.
- **Scheduled Depreciation** = SUM(`amount`) from `depreciation_schedules`; reads $7,950.00 across 4 schedules ($1,987.50 average) for 4 `fixed_assets`.
- **Scheduled Debt Amortization** = SUM(`principal_amount`) from `loan_schedules`; evaluates to $15,000.00 across 2 records dated 2026-08-31 for 2 `loans`.
- **Royalty Accrual Base** = `gross_sales` × agreement fee percentage across 12 records in `franchise_agreements` executed 2026-01-15.

## 3. Account Classifications

| Stored class | Meaning | Normal balance |
| --- | --- | --- |
| `REVENUE` | Operating sales across retail POS, wholesale, and franchise royalty streams. | Credit |
| `COGS` | Direct ingredient usage, packaging materials, and scrap wastage. | Debit |
| `EXPENSE` | Store payroll, property lease costs, logistics routing, and overhead. | Debit |
| `ASSET` | Operating cash (1 `bank_accounts` row), IT assets (78 rows), and equipment (120 rows). | Debit |
| `LIABILITY` | Notes payable (2 `loans` records) and accrued vendor obligations. | Credit |

## 4. Reporting Caveats

- Both `journal_entries` and `journal_lines` contain 0 records as of 2026-08-01 04:00:00; financial statement queries cannot join executed GL journals.
- `waste_log` contains 0 rows; wastage contra-accounts cannot be reconciled against direct store spoilage logs.
- All 12 `franchise_agreements` exist without downstream billing records (`royalty_statements` and `royalty_statement_lines` contain 0 rows).
- Payroll registers (`payroll_runs`, `payroll_lines`) contain 0 rows despite 2 scheduled `pay_periods` (2026-08-17 to 2026-08-31).