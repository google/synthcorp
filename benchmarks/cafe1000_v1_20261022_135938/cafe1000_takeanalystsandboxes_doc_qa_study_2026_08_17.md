# QA Financial Integrity Audit: POS, GL & DoorDash Reconciliation

Audit rules and reconciliation baselines for the `sbx_qa` test suite covering POS tenders, general ledger postings, DoorDash payouts, and duplicate receipt scans as of 2026-08-17 14:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| POS-to-GL Reconciliation | Automated verification matching daily `pos_z_reports` tenders to `qbo_journal_entry` lines. |
| DoorDash Settlement | Net payout verification tying `dd_orders` gross sales to `dd_payouts` after `dd_adjustments`. |
| Duplicate Receipt | Two or more records in `receipts` sharing identical register, timestamp, and amount values. |
| Net Payout Variance | Discrepancy between third-party remittance lines in `dd_payout_lines` and recorded bank deposits. |

## 2. Bespoke Metrics & Formulas

- **POS vs GL Variance** = `pos_z_reports.total_tender` − `qbo_journal_entry.amount`; threshold is exactly $0.00 across all 270 Z-reports ($127,559.43 total POS tender vs $136,456.78 across 128 journal entries).
- **Net DoorDash Disbursement** = SUM(`dd_orders.total_amount`) + SUM(`dd_adjustments.adjustment_amount`) − SUM(`dd_payout_lines.fee_amount`); must reconcile against 16 payouts totaling $27,750.00.
- **Adjustment Leakage Rate** = ABS(SUM(`dd_adjustments.amount`)) ÷ SUM(`dd_orders.amount`); threshold is < 1.00% (currently $-83.10 across 56 rows against $8,372.25 gross across 969 orders, or 0.99%).
- **Duplicate Scan Rate** = COUNT(duplicate `receipts.receipt_id`) ÷ COUNT(`receipts.receipt_id`); threshold is 0.00% across the 12,953 receipt records.

## 3. Status Encodings

| Stored value | Meaning | Counts in audit |
| --- | --- | --- |
| `POSTED` | POS batch successfully cleared and mirrored in QBO journal lines. | Yes |
| `UNRECONCILED` | Variance between tender export and GL entry exceeds $0.00. | Yes |
| `SETTLED` | DoorDash payout disbursed and verified against bank statement files. | Yes |
| `DUPLICATE` | Receipt identified as redundant scan; excluded from revenue aggregates. | No |

## 4. Reporting Caveats

- Tables `sbx_qa_reconciliation_pos_vs_gl`, `sbx_qa_reconciliation_dd_payouts`, and `sbx_qa_duplicate_receipts` currently hold 0 rows and populate only upon audit execution.
- External DoorDash audits `ext_dd_reconciliation_20260805` (20 rows, $181.50) and `ext_dd_reconciliation_20260812` (20 rows, $187.21) exist, while cycles for 2026-08-19 and 2026-08-26 have 0 rows.
- QBO journal entry lines contain 256 debit/credit records summing to $272,913.56; balanced single-sided net entries evaluate to $136,456.78 across 128 rows.
- DoorDash operational data covers 969 orders from 2026-08-07 to 2026-08-14, excluding orders outside this payout window.