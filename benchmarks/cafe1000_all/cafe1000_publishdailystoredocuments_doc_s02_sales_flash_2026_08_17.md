# Store s02 Daily Sales Flash & POS Reconciliation Reference

## 1. Business Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales finalized from register Z-reports, net of discounts and excluding tax. |
| Daily Sales Flash | Same-day operational revenue and void count summary across active store units (stores 1–8). |
| Void Count | Total cancelled transactions or annulled order lines recorded via POS terminals. |
| Z-Report | POS terminal end-of-day register session summary (`pos_s02_z_reports`) resetting accumulators. |

## 2. Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`pos_tickets_raw.net_amount`) matching Z-report batch totals; Store 2 targets $1,654.05 against an 8-store flash total of $8,965.83.
- **Void Count** = COUNT(`receipt_voids.void_id`); flash threshold is 0 voids for Store 2 (network flash records 0 across all 8 stores).
- **Store Ticket Average** = SUM(`pos_s02_tickets.amount`) ÷ COUNT(`pos_s02_tickets.id`), running at $10.42 across 1,996 tickets.
- **Tender Variance** = SUM(`pos_s02_tenders.amount`) − SUM(`pos_s02_tickets.amount`); cumulative Store 2 tenders total $22,019.97 across 1,916 tender rows vs $20,798.50 ticket revenue.

## 3. Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Released register sales total from POS Z-report | Yes |
| `VOID` | Cancelled receipt line or voided ticket (`receipt_voids`) | No |
| `CLOSED` | Balanced and reconciled register session (`register_reconciliations`) | Yes |
| `REFUND` | Post-tender reversal row in `refunds` | No |

## 4. Reporting Caveats

- Flash figures show 0 voids for Store 2 on the report date, though historical Store 2 data includes raw POS void logs in `pos_voids_raw`.
- POS timestamps operate in `America/Los_Angeles`; daily flashes cut off at 23:59:59 before Z-report batch generation.
- Store 2 gross item volume ($21,458.95 across 4,773 ticket items) excludes final tender adjustments, tips, and tax present in `pos_s02_tenders`.
- Flash reports reflect preliminary POS polling; permanent financial audit numbers post after nightly `pos_export_batches` processing.