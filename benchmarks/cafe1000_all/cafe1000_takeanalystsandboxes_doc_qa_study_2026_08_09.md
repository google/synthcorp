# QA Financial Integrity Audit — POS, DoorDash & Scans

Simulation audit baseline as of 2026-08-09 14:00:00 covering POS exports, General Ledger postings, and third-party delivery settlements.

## 1. Terminology

| Term | Definition |
| --- | --- |
| POS to GL Variance | Discrepancy between gross register sales in `pos_z_reports` and postings in `qbo_journal_entry`. |
| DoorDash Settlement Gap | Difference between bank payout transfers in `dd_payouts` and order disbursements in `dd_payout_lines`. |
| Duplicate Scan | Multiple scans captured in `pos_loyalty_scans_raw` or staging table `stg_pos_loyalty_scans`. |
| Tender Reconciliation | Match between tender ledger amounts in `pos_tenders` and terminal totals in `pos_z_reports`. |

## 2. Metrics and Formulas

- **GL Posting Variance** = SUM(`qbo_journal_entry.amount`) − SUM(`pos_z_reports.total_amount`). Audit baseline: 64 entries ($61,618.45) minus 137 Z-reports ($58,477.37) yields an imbalance of $3,141.08.
- **DoorDash Net Variance** = SUM(`dd_payouts.amount`) − (SUM(`dd_payout_lines.amount`) + SUM(`dd_adjustments.amount`)). Baseline: 8 payouts ($15,000.00) vs 60 payout lines ($418.75) and 29 adjustments ($-40.40).
- **Refund Ratio** = SUM(`refunds.amount`) ÷ SUM(`receipts.total_amount`). Baseline: 16 refunds ($72.00) against 6,854 receipts ($66,583.33).
- **POS Tender Equivalence** = SUM(`pos_tenders.amount`) − SUM(`pos_z_reports.total_amount`). Evaluates to $0.00 balance ($58,477.37 across 5,588 tenders vs $58,477.37 across 137 Z-reports).

## 3. Reporting Caveats

- Audit sandbox targets `sbx_qa_reconciliation_pos_vs_gl`, `sbx_qa_reconciliation_dd_payouts`, and `sbx_qa_duplicate_receipts` contain 0 rows; model pipelines remain unpopulated.
- DoorDash settlement timestamps are concentrated: all 8 rows in `dd_payouts` post at 2026-08-07 16:50:00, whereas `dd_orders` (520 rows, $4,449.00) spans 2026-08-01 through 2026-08-09.
- POS sync pipeline recorded 3 failures in `pos_sync_errors` across 64 batches in `pos_export_batches`.
- External delivery audit table `ext_dd_reconciliation_20260805` contains 20 rows ($181.50), while weekly snapshots for 2026-08-12, 2026-08-19, and 2026-08-26 have 0 rows.