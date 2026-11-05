# QA Financial Integrity Audit Reference — sbx_qa Family

## Terminology

| Term | Definition |
| --- | --- |
| POS-to-GL Variance | Net imbalance between POS tenders in `receipt_payments` and credit postings in `journal_lines`. |
| Third-Party Net Payout | Disbursed settlement in `dd_payouts` reconciling `dd_orders` minus deductions in `dd_adjustments`. |
| Duplicate Scan | Multiple reward logging events in `pos_loyalty_scans_raw` sharing the same `receipt_id`. |
| Z-Report Balance | End-of-day register clearing total recorded in `pos_z_reports` matching daily `pos_tenders`. |

## Metric Formulas and Thresholds

- **POS-to-GL Variance** = SUM(`receipt_payments.amount`) − SUM(`journal_lines.amount`). Threshold: $0.00 discrepancy per store-day; evaluated across 9,521 payments ($108,198.01) and 192 journal lines ($99,421.91).
- **DoorDash Payout Discrepancy** = `dd_payouts.amount` − (SUM(`dd_orders.amount`) + SUM(`dd_adjustments.amount`)). Threshold: $0.00 variance across 8 payout events ($15,000.00 total) and 44 adjustments ($-63.00 total).
- **Duplicate Scan Rate** = COUNT(`pos_loyalty_scans_raw.scan_id`) with duplicated `receipt_id` ÷ COUNT(`pos_loyalty_scans_raw.scan_id`). Threshold: 0.00% across all 2,709 scan records.

## Status Encodings

| Stored value | Meaning | Counts toward audit |
| --- | --- | --- |
| `COMPLETED` | Fully settled POS receipt in `receipts` (9,885 rows). | Yes |
| `VOID` | Voided ticket line in `receipt_voids` (195 rows); excluded from sales. | No |
| `REFUND` | Reversal event in `refunds` (24 rows, $104.00 total); debits gross takings. | Yes |
| `ADJUSTMENT` | DoorDash fee or missing-item credit in `dd_adjustments` (44 rows). | Yes |

## Reporting Caveats

- Sandbox audit tables `sbx_qa_reconciliation_pos_vs_gl`, `sbx_qa_reconciliation_dd_payouts`, and `sbx_qa_duplicate_receipts` contain 0 rows; all audit queries must compute directly against staging and core dimensional models.
- All 8 `dd_payouts` records are timestamped exclusively at 2026-08-07 16:50:00; payout comparisons before or after this timestamp yield null settlement rows.
- Core POS receipts span 2026-08-01 through 2026-08-13, but general ledger entries (`journal_entries` and `qbo_journal_entry`) terminate on 2026-08-12, leaving 2026-08-13 POS activity unposted.
- Physical registers total 18 units across 20 store locations (`stores`); the remaining 2 locations transact purely via online channels (`online_orders`).