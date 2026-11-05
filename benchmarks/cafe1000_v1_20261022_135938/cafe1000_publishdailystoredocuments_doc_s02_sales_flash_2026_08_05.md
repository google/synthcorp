# Store s02 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net daily register revenue reported upon closing register sessions via POS Z-reports. |
| Void Count | Total voided transactions or line reversals logged during the store operational cycle. |
| Sales Flash | Rapid preliminary store-level sales summary generated prior to GL journal reconciliation. |

## 2. Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`pos_s02_tickets.total_amount`) where the register shift aligns to a verified `pos_s02_z_reports` record; benchmark for Store 2 is 1042.83.
- **Total Void Count** = COUNT(`receipt_voids.receipt_id`) mapped to the store daily window; benchmark for Store 2 is 0.
- **Average Ticket Baseline** = `pos_s02_tickets.total_amount` / COUNT(`pos_s02_tickets.ticket_id`), averaging $8.76 across 496 historical tickets.
- **Tender Variance Threshold** = SUM(`pos_s02_tenders.amount`) - SUM(`pos_s02_tickets.total_amount`); tolerance limit is $0.00 at shift reconciliation.

## 3. Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Closed and balanced register session from daily Z-report | Yes |
| `VOID` | Cancelled pre-tender or post-tender ticket in `receipt_voids` | No |
| `REFUND` | Post-tender item reversal stored in `refunds` table | Deducted |

## 4. Reporting Caveats

- Store 2 flash shows 1042.83 in ZREL net sales and 0 voids; across all 8 active stores in the flash report, void counts are 0, with net sales ranging from 637.18 (Store 6) to 1206.95 (Store 1).
- POS dataset `pos_s02_tickets` contains 496 records ($4,347.40 gross) across 12 `pos_s02_z_reports` spanning 2026-08-01 to 2026-08-04.
- Tender settlements in `pos_s02_tenders` total 477 records for $4,589.05 ($9.62 average); variance against ticket amounts reflects non-finalized cash drawer adjustments and tip totals.
- Raw operational items for Store 2 reside in `pos_s02_ticket_items` (1046 records, $4,486.75 gross, $4.29 average ticket item).