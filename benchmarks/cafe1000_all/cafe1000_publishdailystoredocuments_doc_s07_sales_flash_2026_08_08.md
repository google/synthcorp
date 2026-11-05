# Store s07 Daily Sales Flash & ZREL Reconciliations

Daily revenue flash reporting and POS audit metrics for Store 7 (s07) and network peer stores covering the operational period 2026-08-01 through 2026-08-08.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue reported on register Z-readings after discounts and voids, excluding sales tax. |
| Daily Sales Flash | Preliminary intra-day or end-of-day revenue extraction aggregated per store prior to final GL posting. |
| Void Count | Total aborted transactions logged in POS register sessions before payment tender. |
| Register Reconciliation | End-of-day balancing record matching drawer cash counts, card settlements, and Z-totals. |

## 2. Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`net_sales`) from daily Z-reports; Store 7 flash value is 1038.88 (network range: Store 5 at 898.98 to Store 1 at 1610.35).
- **Void Count** = COUNT(`receipt_voids.id`); reports 0 across all 8 flash store feeds (Stores 1–8).
- **Average Ticket** = `pos_s07_tickets.gross_revenue` ($5,296.53) ÷ `pos_s07_tickets.volume` (583 tickets) = $9.08.
- **Tender Surcharge/Tax Ratio** = (`pos_s07_tenders.amount` [$5,684.31] − `pos_s07_tickets.amount` [$5,296.53]) ÷ `pos_s07_tickets.amount` = +7.32%.

## 3. Status and Report Encodings

| Stored Value | Meaning | Counts Toward Flash Sales |
| --- | --- | --- |
| `ZREL` | Reconciled register batch Z-report sales total. | Yes |
| `VOID` | Cancelled pre-tender transaction line (`receipt_voids` = 122 rows). | No |
| `REFUND` | Post-tender reversal (`refunds` = 16 rows, $72.00 total). | No |
| `ACTIVE` | Open register session in `register_sessions` (144 total rows). | No |

## 4. Reporting Caveats

- Flash reporting lists 0 voids across Stores 1–8 for the flash date, though system-wide void logs contain 122 `receipt_voids` and 101 `pos_voids_raw` across the full simulation window.
- Store 7 logged 583 tickets ($5,296.53), 1,266 ticket items ($5,463.25), and 564 tenders ($5,684.31) across 14 Z-reports (`pos_s07_z_reports`) between 2026-08-01 and 2026-08-07.
- Flash ZREL net sales across the 8 benchmark stores total 9,104.80 (Store 1: 1610.35, Store 2: 1494.05, Store 3: 957.06, Store 4: 970.54, Store 5: 898.98, Store 6: 1026.01, Store 7: 1038.88, Store 8: 1108.94).
- Register reconciliations require checking `register_reconciliations` (144 rows) against `cardproc_batches` (64 rows, $57,764.15) and `cash_drawer_counts` (144 rows).