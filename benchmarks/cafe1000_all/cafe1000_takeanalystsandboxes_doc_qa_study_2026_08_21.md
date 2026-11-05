# QA Financial Integrity Audit Reference (sbx_qa)

## 1. Terminology

| Term | Definition |
| --- | --- |
| POS-to-GL Variance | Difference between batch totals in `pos_z_reports` and debit/credit postings in `journal_lines` / `qbo_journal_entry`. |
| DD Payout Discrepancy | Net difference between remittance in `dd_payouts` ($27,750.00) and settled rows in `dd_payout_lines` plus `dd_adjustments`. |
| Duplicate Receipt Scan | Repeated instances of identical receipt identifiers logged across `receipts` or staging tables (`pos_tickets_raw`). |
| DoorDash Adjustment | Line-item chargebacks or platform fee corrections recorded in `dd_adjustments` (68 rows totaling $-103.25). |

## 2. Bespoke Formulas and Thresholds

- **POS vs GL Balance Discrepancy** = ABS(SUM(`pos_z_reports.total_amount`) - SUM(`journal_lines.amount`)); flag when > $0.00 (POS baseline: $166,565.95; GL baseline: $178,118.68 across 320 lines).
- **DoorDash Net Payout Variance** = `dd_payouts.amount` - (SUM(`dd_payout_lines.amount`) + SUM(`dd_adjustments.amount`)); audited per weekly cycle across 16 payout records (threshold: > ±$0.01).
- **Duplicate Receipt Rate** = (COUNT(`receipts.receipt_id`) - COUNT(DISTINCT `receipts.receipt_id`)) / COUNT(`receipts.receipt_id`); threshold is > 0.00% across the 16,112 total receipts.
- **Refund-to-Sales Exposure** = SUM(`refunds.amount`) / SUM(`receipts.total_amount`); threshold > 0.25% (operational baseline is $264.00 across 40 refund records on $178,032.88 gross sales).

## 3. Reconciliation Status Encodings

| Stored value | Meaning | Counts toward audit discrepancy |
| --- | --- | --- |
| `MATCHED` | POS tender total ties exactly to GL daily journal entries. | No |
| `DISCREPANT` | Imbalance identified between register sessions and GL postings. | Yes |
| `ADJUSTED` | Payout reconciled after applying negative `dd_adjustments`. | No |
| `UNRECONCILED` | Third-party or POS batch without matching GL/bank statement lines. | Yes |

## 4. Reporting Caveats

- `sbx_qa_reconciliation_pos_vs_gl`, `sbx_qa_reconciliation_dd_payouts`, and `sbx_qa_duplicate_receipts` currently contain 0 rows and must be populated by pipeline execution.
- External DoorDash reconciliation files `ext_dd_reconciliation_20260819` and `ext_dd_reconciliation_20260826` contain 0 rows; reconciliation is active only for dates `20260805` (20 rows, $181.50) and `20260812` (20 rows, $187.21).
- `journal_entries` contains 162 rows, while `qbo_journal_entry` contains 160 rows, reflecting an unposted 2-entry timing gap.
- POS sync failures logged in `pos_sync_errors` (10 rows) must be filtered prior to scanning for duplicate receipt keys.