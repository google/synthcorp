# Store s03 Daily Sales Flash Reference

Operational flash metrics and register reconciliation rules covering company stores (s01–s08) through 2026-08-05.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL | End-of-day register reconciliation report (`pos_z_reports` / `register_reconciliations`) establishing final net sales. |
| Flash Net Sales | Operational net revenue calculated immediately at close prior to GL posting. Store s03 flash net sales is $704.65. |
| Void Count | Cancelled transactions recorded prior to tender finalization (`receipt_voids` / `pos_voids_raw`). |
| Tender Reconciliation | Variance between tendered receipts (`pos_s03_tenders`) and closed register drawer counts (`cash_drawer_counts`). |

## 2. Bespoke Metric Formulas & Thresholds

- **ZREL Net Sales** = SUM(`net_amount`) FROM `pos_z_reports` WHERE `store_id = 3`. For store s03, this totals $704.65 across reporting registers.
- **Total Void Count** = COUNT(`void_id`) FROM `receipt_voids` WHERE `store_id = 3` AND `is_post_tender = FALSE`. Current flash value is 0.
- **Average Ticket Size** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) FROM `pos_s03_tickets`. Store s03 baseline is $9.60 over 320 tickets ($3,072.04 total).
- **Tender Variance Threshold** = ABS(SUM(`tender_amount`) FROM `pos_s03_tenders` − SUM(`drawer_actual`) FROM `cash_drawer_counts`). Flag audit if variance > $5.00.

## 3. Status Encodings

| Stored value | Meaning | Counts toward flash net sales |
| --- | --- | --- |
| `ZREL` | Reconciled register batch report. | Yes |
| `CLOSED` | Completed register session (`register_sessions`). | Yes |
| `VOID` | Pre-tender line or ticket cancellation (`receipt_voids`). | No |
| `REFUND` | Settled return transaction (`refunds`). 8 rows corporate-wide. | No |

## 4. Reporting Caveats

- Flash figures reflect store s03 net sales ($704.65) with 0 voids; across all 8 reporting units (s01–s08), void count sits at 0 for this batch.
- Store s03 logged 8 `pos_s03_z_reports` across 304 tenders ($3,247.14 tender gross) and 737 ticket items ($3,164.75 item gross).
- Corporate raw logs show 55 entries in `pos_voids_raw` and 75 in `receipt_voids`, but store s03 flash reporting window contains 0 voided tickets.
- Register reconciliations (`register_reconciliations`, 90 rows) lock at end of day; do not mix pre-settlement POS syncs (`pos_sync_errors`, 2 rows) with finalized Z-reports.