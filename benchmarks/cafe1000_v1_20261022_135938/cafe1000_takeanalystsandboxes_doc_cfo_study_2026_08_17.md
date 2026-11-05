# CFO Cash Bridge and Liquidity Reference

## Terminology

| Term | Definition |
| --- | --- |
| Cash Bridge | Net reconciliation linking opening book cash to closing liquid cash across operating days. |
| AR Clearance | Realized cash from customer/wholesale collections posted to bank from `qbo_payment`. |
| AP Disbursement | Outflow settlement for vendor invoices recorded via `ap_payments` and `qbo_bill_payment`. |
| Drawer Variance | Physical register cash deviation captured between counts and expected tender totals. |

## Bespoke Metric Formulas

- **Operating Cash Collections** = SUM(`bank_transactions.amount`) from operating account transactions ($102,726.77 total across 32 rows, 2026-08-02 through 2026-08-17).
- **AP Settlement Outflow** = SUM(`ap_payments.amount`) matching `qbo_bill_payment` ($4,587.79 total across 18 transactions, 2026-08-07 to 2026-08-14).
- **Cumulative Net Cash Variance** = SUM(`int_cash_variances.variance_amount`) across all registers (net $-15.00 over 162 records, averaging $-0.09 per session).
- **Committed Payroll Drain** = SUM(`bbpay_pay_run.gross_pay`) across pay runs ($84,950.00 across 2 runs, 2026-08-08 and 2026-08-15).

## Status Encodings

| Stored value | Meaning | Included in Cash Bridge |
| --- | --- | --- |
| `POSTED` | Confirmed bank statement clearing line (99 rows, $234,360.92 total). | Yes |
| `SETTLED` | Credit card merchant batch settled to cash (128 rows, $2,854.04). | Yes |
| `CLEARED` | Executed vendor bill payment in general ledger (18 rows, $4,587.79). | Yes |
| `UNRECONCILED` | Variance flagged between POS drawer counts and bank deposits. | No |

## Reporting Caveats

- `sbx_cfo_cash_bridge` and `sbx_cfo_cash_bridge_v2` contain 0 populated rows; bridge metrics must query `bank_statement_lines`, `qbo_payment`, and `ap_payments` directly.
- `fin_mart_cash_position` covers only 5 daily reporting snapshots (2026-08-12 to 2026-08-16); prior August dates require manual roll-forward from `bank_statement_files`.
- AP disbursements cover only $4,587.79 of $69,764.08 billed in `qbo_bill`, leaving $299,743.60 open across 10 records in `fin_mart_ap_aging`.
- Wholesale receivables collection shows $109,769.75 across 128 `qbo_payment` records, while $186,465.00 remains tracked in `fin_mart_ar_aging`.