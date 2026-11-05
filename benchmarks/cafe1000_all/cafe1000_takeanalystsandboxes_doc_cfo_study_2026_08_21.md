# CFO Cash Bridge and Liquidity Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cash Bridge | Daily liquidity reconciliation linking ledger movements in `bank_transactions` to statement clearing records. |
| Card Settlement | Merchant processor batch settlements captured in `card_settlements`. |
| AP Disbursement | Outgoing vendor cash settlements logged in `ap_payments` and `qbo_bill_payment`. |
| AR Collection | Inflow receipts applied to open account balances logged in `qbo_payment`. |

## 2. Bespoke Metric Formulas and Thresholds

- **Operating Cash Flow** = SUM(`amount`) from `bank_transactions`; spans 2026-08-02 to 2026-08-21 across 36 rows totaling $136,092.06 (average $3,780.34 per record).
- **AP Liquidity Drain** = SUM(`amount`) from `ap_payments`; spans 2026-08-07 to 2026-08-14 across 18 rows totaling $4,587.79 (average $254.88 per record).
- **Working Capital Aging Spread** = SUM(`amount`) from `fin_mart_ar_aging` ($376,365.00 across 360 rows) minus SUM(`amount`) from `fin_mart_ap_aging` ($562,367.36 across 18 rows).
- **Cash Drawer Variance** = SUM(`amount`) from `int_cash_variances`; spans 2026-08-08 to 2026-08-20 across 234 records totaling -$18.00 (average -$0.08 per record).

## 3. Reporting Caveats

- Tables `sbx_cfo_cash_bridge` and `sbx_cfo_cash_bridge_v2` hold 0 rows as of 2026-08-21 14:00:00; cash position reporting must query `fin_mart_cash_position` (9 rows, 2026-08-12 to 2026-08-20).
- `bank_statement_lines` contains 119 records totaling $296,436.03 (2026-08-01 to 2026-08-21), whereas general ledger `bank_transactions` contains 36 rows totaling $136,092.06, reflecting unposted timing differences.
- `card_settlements` captures 160 records totaling $3,744.72 (2026-08-01 to 2026-08-20), while `qbo_payment` captures 160 transactions totaling $144,025.69 (2026-08-02 to 2026-08-21).
- Outbound disbursements in `ap_payments` and `qbo_bill_payment` exist only for the 8-day window of 2026-08-07 through 2026-08-14 (18 records, $4,587.79); do not extrapolate AP cash outflows across the full month.