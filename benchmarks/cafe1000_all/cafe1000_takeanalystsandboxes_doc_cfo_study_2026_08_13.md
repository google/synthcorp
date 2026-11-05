# CFO Cash Bridge and Liquidity Position Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| Bank Statement Line | Cash transaction record in `bank_statement_lines`; 71 lines totaling $173,381.20 across 14 statement files. |
| AP Disbursement | Settled trade supplier payment in `ap_payments` matching `qbo_bill_payment` entries. |
| Partner Remittance | Third-party off-premise sales clearing from `dd_payouts` and `ue_settlements`. |
| Card Batch Settlement | Net credit card clearing receipt recorded in `card_settlements` (96 rows, $2,080.43). |

## Bespoke Metric Formulas

- **Operating Cash Inflow** = SUM(`amount`) FROM `bank_statement_lines` ($173,381.20 total, averaging $2,441.99 across 71 entries from 2026-08-01 to 2026-08-13).
- **AP Settlement Outflow** = SUM(`amount`) FROM `ap_payments` ($2,230.93 across 9 records on 2026-08-07; reconciles with `qbo_bill_payment`).
- **Partner Settlement Total** = SUM(`amount`) FROM `dd_payouts` ($15,000.00, 8 records) + SUM(`amount`) FROM `ue_settlements` ($11,500.00, 8 records), all settled 2026-08-07 16:50:00.
- **Net Drawer Cash Variance** = SUM(`variance_amount`) FROM `int_cash_variances` ($-11.00 net variance across 90 records, averaging $-0.12 from 2026-08-08 to 2026-08-12).

## Working Capital Ledger Positions

| Ledger Component | Source Table | Row Count | Aggregate Amount |
| --- | --- | --- | --- |
| Accounts Payable Aging | `fin_mart_ap_aging` | 2 | $51,917.60 |
| Accounts Receivable Aging | `fin_mart_ar_aging` | 40 | $32,460.00 |
| General Ledger Summary | `fin_mart_gl_summary` | 2 | $9,302.51 |
| Scheduled Loan Principal | `loan_schedules` | 2 | $15,000.00 |

## Reporting Caveats

- Sandbox tables `sbx_cfo_cash_bridge` and `sbx_cfo_cash_bridge_v2` contain 0 rows as of 2026-08-13 14:00:00; models must construct directly from core staging and mart tables.
- Tables `cash_forecasts`, `cash_forecast_lines`, `credit_facilities`, and `loan_payments` contain 0 rows, preventing automated debt amortization variance checks.
- `fin_mart_cash_position` contains 1 single row dated 2026-08-12; historical cash movement bridges must query `bank_transactions` (20 rows, $75,380.86, 2026-08-02 to 2026-08-13).
- All 9 `ap_payments` occurred exclusively on 2026-08-07 ($2,230.93); AP outflows cannot be bridged on other operational dates.