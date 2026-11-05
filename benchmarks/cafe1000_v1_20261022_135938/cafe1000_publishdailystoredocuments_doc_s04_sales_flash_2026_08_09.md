# Store s04 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales recognized upon Z-report terminal session closing and register reconciliation. |
| Void Count | Count of cancelled lines or tickets recorded in `pos_voids_raw` or `receipt_voids`. |
| Flash Report | Daily preliminary store revenue roll-up generated prior to general ledger posting. |

## Metric Formulas & Thresholds

- **ZREL Net Sales** = SUM(`ticket_net_amount`) from `pos_tickets_raw` matching closed `pos_z_reports`. Store 4 current flash is $1,001.98.
- **Flash Void Count** = COUNT(`void_id`) from `receipt_voids` / `pos_voids_raw` for the operating day. Current flash report shows 0 voids for Store 4.
- **Register Cash Variance** = `actual_counted` - `expected_amount` from `cash_drawer_counts`. Variances exceeding $5.00 require audit review.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Z-report released terminal transaction | Yes |
| `VOID` | Voided line item or ticket session | No |
| `REFUND` | Settled return transaction (`refunds`) | No |

## Store Flash Summary

| Store ID | Code | ZREL Net Sales ($) | Void Count |
| --- | --- | --- | --- |
| 1 | s01 | 1503.43 | 0 |
| 2 | s02 | 1383.44 | 0 |
| 3 | s03 | 895.77 | 0 |
| 4 | s04 | 1001.98 | 0 |
| 5 | s05 | 864.76 | 0 |
| 6 | s06 | 993.43 | 0 |
| 7 | s07 | 805.05 | 0 |
| 8 | s08 | 884.14 | 0 |

## Reporting Caveats

- Store 4 lifetime partition contains 696 `pos_s04_tickets` ($6,782.78) and 16 `pos_s04_z_reports` from 2026-08-01 through 2026-08-08.
- Flash report records 0 voids for all 8 reporting stores, whereas database table `receipt_voids` contains 136 system-wide historical void records.
- `pos_s04_tenders` totals 656 rows ($7,132.89), exceeding ticket net totals due to tip collection and tender splits.
- Flash captures settled registers up to simulation time 2026-08-09 15:30:00; partial sessions post to the next daily reconciliation.