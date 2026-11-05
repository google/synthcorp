# QA Financial Integrity Audit Reference

Operational window 2026-07-18 to 2026-08-25 across 26 stores; simulation benchmark at 2026-08-25 14:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| POS-to-GL Variance | Delta between Z-report totals (`pos_z_reports.amount`) and GL journal entries (`qbo_journal_entry.amount`). |
| DoorDash Payout Discrepancy | Net variance between order totals (`dd_orders`), payouts (`dd_payouts`), and adjustments (`dd_adjustments`). |
| Duplicate Scan | A receipt identifier (`receipts.receipt_id`) scanned multiple times in `pos_loyalty_scans_raw`. |
| Sync Fault | POS export batch dropping records before GL posting, tracked in `pos_sync_errors` (11 rows). |

## 2. Bespoke Metrics

- **POS vs GL Balance** = SUM(`pos_z_reports.amount`) − SUM(`qbo_journal_entry.amount`). Ground truth: POS Z-reports $209,595.58 (408 records) vs QBO journal entries $222,231.31 (192 records).
- **DoorDash Net Remittance** = SUM(`dd_payouts.amount`) − (SUM(`dd_orders.amount`) + SUM(`dd_adjustments.amount`)). Ground truth: payouts $42,500.00 (24 rows), orders $11,983.75 (1,400 rows), adjustments -$119.45 (82 rows).
- **Duplicate Scan Rate** = COUNT(duplicate `receipts.receipt_id`) ÷ COUNT(`pos_loyalty_scans_raw.receipt_id`). Audit threshold is > 0.00% across 5,428 raw loyalty scans.
- **Tender Cleared Delta** = SUM(`receipt_payments.amount`) − SUM(`pos_tenders.amount`). Ground truth: $233,168.91 (18,425 rows) vs $209,595.58 (16,699 rows).

## 3. Status Encodings

| Stored value | Meaning | Counts toward audit |
| --- | --- | --- |
| `MATCHED` | POS tender perfectly mirrors GL journal entry line. | Yes |
| `VARIANCE` | Discrepancy exceeds $0.00 threshold between POS and GL. | Yes |
| `PENDING_DD` | Payout received but `ext_dd_reconciliation_*` unmatched. | Yes |
| `UNPOSTED` | POS batch flagged in `pos_sync_errors` (11 records). | No |

## 4. Reporting Caveats

- Sandbox audit tables `sbx_qa_reconciliation_pos_vs_gl`, `sbx_qa_reconciliation_dd_payouts`, and `sbx_qa_duplicate_receipts` contain 0 rows; calculations must execute against base tables.
- Reconciliation table `ext_dd_reconciliation_20260826` has 0 rows; third-party DoorDash external logs end with `ext_dd_reconciliation_20260819` (20 rows, $136.44).
- `refunds` total 48 records ($352.00) while `receipt_voids` total 372 rows; voids cancel prior to settlement and do not post to refunds.
- Receipts cover 32,629 transactions ($338,740.99) from 2026-07-18 to 2026-08-25, whereas DoorDash payouts run only from 2026-08-07 to 2026-08-21.