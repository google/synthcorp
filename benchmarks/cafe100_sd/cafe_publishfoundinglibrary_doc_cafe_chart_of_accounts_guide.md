# Chart of Accounts and Financial Accounting Guide

Snapshot at `2026-08-01 04:00:00`: 32 `gl_accounts`, 4 `cost_centers`, 1 `bank_accounts` row, 1 `budgets` row, and 4 `budget_lines` totaling $36,100.00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| General Ledger Account | One of 32 rows in `gl_accounts` across Assets, Liabilities, Equity, Revenue, COGS, and Operating Expenses. |
| Cost Center | Operational allocation unit in `cost_centers` (4 active rows) linked to `journal_lines` and `budget_lines`. |
| Journal Entry | Double-entry header in `journal_entries` with balanced debit and credit legs in `journal_lines`. |
| Operational Budget | Two-week financial plan in `budgets` (1 row) broken down into `budget_lines` (4 rows, avg $9,025.00). |
| AP Payment | Disbursement in `ap_payments` settling posted `supplier_invoices` across 6 `suppliers` and 4 `service_vendors`. |

## 2. Accounting Metrics & Formulas

- **Journal Balance Check** = `SUM(debit) - SUM(credit)` in `journal_lines` grouped by `journal_entry_id`; must equal `$0.00`.
- **Total Budgeted Allocation** = `SUM(amount)` in `budget_lines` = `$36,100.00` across 4 lines (`$9,025.00` average per line).
- **Card Settlement Net** = `gross_amount - fee_amount` in `card_settlements`, reconciled to `bank_transactions` across 1 `bank_accounts` row.
- **Uninvoiced PO Commitment** = `SUM(total_amount)` in `purchase_orders` (`$1,111.80` across 2 orders, 9 `purchase_order_lines` on `2026-08-01`) where `supplier_invoices` = 0.
- **Gift Card Float Liability** = `SUM(amount)` in `gift_card_transactions` (`$2,150.00` across 60 cards on `2026-08-01`, avg `$35.83`) prior to redemption.

## 3. Ledger & Subsystem State Encodings

| Table / Domain | Stored Rows | Gross Amount | Counts in Posted GL (`journal_lines`) |
| --- | --- | --- | --- |
| `gl_accounts` | 32 | N/A | Chart master (Assets, Liabilities, Equity, Revenue, COGS, OpEx) |
| `cost_centers` | 4 | N/A | Dimension master (4 active centers) |
| `budget_lines` | 4 | $36,100.00 | No (budget tracking only; 1 `budgets` header) |
| `gift_card_transactions` | 60 | $2,150.00 | No (`journal_entries` = 0 at `2026-08-01 04:00:00`) |
| `purchase_orders` | 2 | $1,111.80 | No (0 `goods_receipts`, 0 `supplier_invoices`, 0 `ap_payments`) |
| `journal_entries` / `journal_lines` | 0 / 0 | $0.00 | Yes (authoritative posted double-entry ledger) |

## 4. Reporting Caveats

- **Cost Center Scope**: Although documentation references five functional areas (counter, online, catering, roasting, general overhead), `cost_centers` and `budget_lines` contain exactly 4 rows each; never hardcode a 5-way split.
- **Unposted Subledgers**: At `2026-08-01 04:00:00`, `journal_entries`, `journal_lines`, `bank_transactions`, `card_settlements`, and `ap_payments` all have 0 rows. Subledger activity in `gift_card_transactions` ($2,150.00) and `purchase_orders` ($1,111.80) has not yet posted to the GL.
- **Payroll Accrual Window**: `pay_periods` contains 1 record dated `2026-08-14` for 14 `employees` (hired `2026-07-25`), with 0 `payroll_runs` and 0 `payroll_lines` posted.