# CFO Cash Bridge and Liquidity Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| Cash Bridge | Daily variance walk linking ledger activity (`journal_lines`) to bank transactions (`bank_transactions`). |
| Card Settlement | Net merchant batch settlement to operating treasury from POS tenders (`card_settlements`). |
| AP Disbursement | Cash outflow clearing vendor bills (`ap_payments`, matching `qbo_bill_payment`). |
| Drawer Variance | Physical register cash discrepancy stored in `int_cash_variances` across register shifts. |

## Metric Formulas and Thresholds

- **Net Statement Volume** = SUM(`amount`) from `bank_statement_lines`; totals $366,093.56 across 147 records (2026-08-01 to 2026-08-25).
- **AP Cash Outflow** = SUM(`payment_amount`) from `ap_payments`; totals $7,215.77 across 27 payment transactions (2026-08-07 to 2026-08-21).
- **AR Cash Inflow** = SUM(`amount`) from `qbo_payment`; totals $180,621.94 across 192 transactions (2026-08-02 to 2026-08-25).
- **Net Drawer Cash Variance** = SUM(`variance_amount`) from `int_cash_variances`; totals $-29.00 across 306 records (2026-08-08 to 2026-08-24).

## Cash Flow Encodings

| Stored Entity / Source | Record Meaning | Counts in Cash Bridge |
| --- | --- | --- |
| `bank_accounts` (1 row) | Primary corporate treasury account | Yes; anchors all 48 `bank_transactions` ($170,102.25) |
| `card_settlements` (192 rows) | Store card batch settlements ($4,696.21) | Yes; daily card clearing bridge |
| `dd_payouts` (24 rows) | DoorDash channel net settlements ($42,500.00) | Yes; delivery operating cash inflow |
| `ue_settlements` (24 rows) | UberEats channel net settlements ($30,900.00) | Yes; delivery operating cash inflow |

## Reporting Caveats

- `sbx_cfo_cash_bridge` and `sbx_cfo_cash_bridge_v2` contain 0 rows; analysts must pull production metrics from `fin_mart_cash_position` (13 rows, window 2026-08-12 to 2026-08-24).
- Open payable obligations in `fin_mart_ap_aging` show $826,575.76 across 26 records, while actual executed cash payables in `ap_payments` total $7,215.77 across 27 rows.
- Long-term liquidity excludes financing payments; `loan_payments` has 0 rows, with 2 records in `loan_schedules` scheduled for $15,000.00 due on 2026-08-31.
- Register drawer reconciliations cover 450 records across 24 `registers`, with actual drawer counts logged in `cash_drawer_counts` (450 rows).