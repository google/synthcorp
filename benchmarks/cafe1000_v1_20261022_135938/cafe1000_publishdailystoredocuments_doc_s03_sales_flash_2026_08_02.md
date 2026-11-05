# Store s03 Daily Sales Flash Reference

Store 3 (s03) daily flash reporting covering 2026-08-01 through 2026-08-02: 92 tickets ($854.34 gross), 210 ticket items ($876.75), 90 tenders ($919.39), and 2 Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL | Z-Report Release; register net revenue cleared for daily flash feeds. |
| Flash Report | Preliminary daily register export before general ledger finalization. |
| Void Count | Total tickets or line items cancelled before payment capture. |
| Z-Report | End-of-session register reconciliation tally generated per terminal. |

## 2. Metric Formulas

- **ZREL Net Sales** = SUM(`pos_z_reports.net_sales`) for cleared register sessions. Evaluates to $696.91 for Store 3 on 2026-08-01 (Store 1: $1,275.24, Store 2: $1,123.57, Store 4: $693.78, Store 5: $616.10, Store 6: $790.87, Store 7: $755.10, Store 8: $718.30).
- **Void Count** = COUNT(`pos_voids_raw.id`) per store session; Store 3 records exactly 0 voids.
- **Ticket Average** = SUM(`pos_s03_tickets.amount`) ÷ COUNT(`pos_s03_tickets.id`); Store 3 averages $9.29 across 92 tickets.
- **Tender Variance** = SUM(`pos_s03_tenders.amount`) − SUM(`pos_s03_tickets.amount`); Store 3 registers $919.39 tenders against $854.34 gross tickets (+$65.05 variance).

## 3. Status and Record Encodings

| Stored value | Meaning | Counts toward flash net sales |
| --- | --- | --- |
| `ZREL` | Released register session settlement | Yes |
| `VOID` | Cancelled pre-settlement entry | No |

## 4. Reporting Caveats

- Flash net sales for Store 3 reflect $696.91 across 2 Z-reports from 2026-08-01; do not blend with enterprise `receipts` (1,537 rows, $14,211.21).
- Store 3 records 0 voids locally despite 13 network rows in `pos_voids_raw` and 31 rows in `receipt_voids`.
- Tender totals ($919.39 across 90 records) exceed ticket totals ($854.34) due to tips and cash drawer reconciliation discrepancies across the 36 enterprise register sessions.