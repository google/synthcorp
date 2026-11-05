# Store s07 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL | POS Z-report reconciled net sales extracted from closed register batches. |
| Daily Sales Flash | Preliminary intra-day/eod revenue snapshot prior to general ledger close. |
| Void Count | Total voided transaction records logged in the register session for the flash date. |

## 2. Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`net_amount`) from POS Z-reports (`pos_s07_z_reports`); Store 7 flash value is 744.50.
- **Store Flash Void Count** = COUNT(`pos_void_id`) from register void logs (`receipt_voids` / `pos_voids_raw`); flash value is 0.
- **Ticket Average** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s07_tickets`; Store 7 cumulative average is $9.01 ($3,828.00 across 425 tickets).
- **Tender Variance** = SUM(`pos_s07_tenders.amount`) ($4,117.45) − SUM(`pos_s07_tickets.total_amount`) ($3,828.00); variance threshold is $0.00 at day close.

## 3. Status and Report Encodings

| Stored Value | Meaning | Counts Toward Sales Flash |
| --- | --- | --- |
| `ZREL` | Reconciled register Z-report closure | Yes |
| `VOID` | Cancelled receipt logged in `receipt_voids` (90 total rows) | No |
| `RECON` | Balanced drawer in `register_reconciliations` (108 total rows) | Yes |
| `REFUND` | Settled line refund in `refunds` (8 total rows) | No |

## 4. Reporting Caveats

- Store 7 (store_id: 7) records 744.50 in ZREL net sales and 0 voids; all 8 reporting stores reflect 0 voids in this flash cycle.
- Total flash net sales across all 8 stores equals 6,679.72 (Store 1: 1327.84, Store 2: 1048.9, Store 3: 663.27, Store 4: 860.96, Store 5: 796.3, Store 6: 582.89, Store 7: 744.5, Store 8: 655.06).
- Historical operational baseline for Store 7 spans 10 Z-reports (`pos_s07_z_reports`) between 2026-08-01 and 2026-08-05.
- Store 7 item gross revenue (`pos_s07_ticket_items`: $3,945.25 across 917 items) exceeds ticket gross revenue ($3,828.00) due to line discounts.