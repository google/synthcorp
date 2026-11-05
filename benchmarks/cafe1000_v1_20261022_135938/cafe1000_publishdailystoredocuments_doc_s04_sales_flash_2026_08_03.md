# Store s04 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue extracted from closed and released POS Z-reports (`pos_z_reports`, `pos_s04_z_reports`). |
| Void Count | Total voided line items or tickets recorded in `pos_voids_raw` or `receipt_voids` for the reporting store. |
| Sales Flash | Daily store summary metric comparing reconciled revenue across active stores (Stores 1 through 8). |

## 2. Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`net_amount`) from POS Z-reports where reconciliation status is `ZREL`. Store 4 flash net sales equals $804.38 (peer store range: $577.89 at Store 6 to $1,061.89 at Store 2).
- **Store Flash Void Count** = COUNT(`void_id`) aggregated from register void logs. Flash reports reflect 0 voids for Store 4 and all other stores in the flash summary batch.
- **Store 4 Gross Ticket Volume** = SUM(`pos_s04_tickets.gross_amount`); reads 161 tickets totaling $1,622.17 (average ticket $10.08).
- **Store 4 POS Tender Total** = SUM(`pos_s04_tenders.amount`); reads 150 tender records totaling $1,719.28 (average tender $11.46).

## 3. Status Encodings

| Stored value | Meaning | Counts toward flash net sales |
| --- | --- | --- |
| `ZREL` | Z-Report Released: daily terminal closing report reconciled and published. | Yes |
| `VOID` | Voided transaction logged in POS; 26 entries in `pos_voids_raw`, 46 in `receipt_voids`. | No |

## 4. Reporting Caveats

- Store 4 flash sales ($804.38) represent reconciled ZREL register balances, not raw gross ticket sums ($1,622.17 across 384 item lines).
- `pos_s04_z_reports` contains 4 records covering the operational window 2026-08-01 through 2026-08-02.
- The flash summary table reports 0 voids for Store 4, while the central database tracks 26 global rows in `pos_voids_raw`.
- POS tender counts (150 rows) and ticket counts (161 rows) for Store 4 differ due to split tenders or unclosed sessions.