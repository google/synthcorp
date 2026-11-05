# Store s01 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Z-Report Released net sales tallied upon register session close and reconciliation. |
| Sales Flash | Preliminary end-of-day revenue snapshot aggregated before final GL posting. |
| Register Reconciliation | POS cash drawer and tender balancing recorded in `register_reconciliations`. |
| Void Count | Sum of cancelled items or tickets (`pos_voids_raw`) excluded before settlement. |

## Bespoke Metrics

- **ZREL Net Sales** = SUM(`pos_z_reports.net_sales`); Store 1 evaluates to $1,275.24 across 3 `pos_s01_z_reports`.
- **Flash Void Count** = COUNT(`void_id`) matching store register sessions; evaluates to 0 across stores 1–8.
- **Gross Ticket Revenue** = SUM(`total_amount`) from `pos_s01_tickets`; evaluates to $1,384.50 across 141 tickets for Store 1.
- **Tendered Revenue** = SUM(`amount`) from `pos_s01_tenders`; evaluates to $1,472.97 across 137 tender records for Store 1.

## Store Flash Benchmark

| Store ID | ZREL Net Sales ($) | Void Count | Raw POS Tickets | Z-Reports |
| --- | --- | --- | --- | --- |
| 1 | 1,275.24 | 0 | 141 | 3 |
| 2 | 1,123.57 | 0 | 124 | 3 |
| 3 | 696.91 | 0 | 92 | 2 |
| 4 | 693.78 | 0 | 86 | 2 |
| 5 | 616.10 | 0 | 102 | 2 |
| 6 | 790.87 | 0 | 75 | 2 |
| 7 | 755.10 | 0 | 90 | 2 |
| 8 | 718.30 | 0 | 83 | 2 |

## Status Encodings

| Stored Value | Meaning | Counts Toward Flash Sales |
| --- | --- | --- |
| `ZREL` | Released register session reconciliation total. | Yes |
| `VOID` | Cancelled line or transaction in `pos_voids_raw`. | No |
| `CLOSED` | Balanced register session in `register_sessions`. | Yes |

## Reporting Caveats

- Daily sales flash summary tables show 0 voids for stores 1–8, even though the raw database retains 31 `receipt_voids` and 13 `pos_voids_raw`.
- Store 1 gross ticket amount ($1,384.50) exceeds ZREL net sales ($1,275.24) due to item discounts and promotional adjustments.
- Store 1 tender captures ($1,472.97 across 137 records) exceed gross ticket totals by $88.47 due to gratuities and over-tenders.
- Flash aggregations reflect 36 register sessions across 18 registers spanning the 2026-08-01 through 2026-08-02 operational window.