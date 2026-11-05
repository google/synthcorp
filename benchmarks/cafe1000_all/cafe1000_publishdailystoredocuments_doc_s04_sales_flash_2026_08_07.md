# Store s04 Daily Sales Flash & Revenue Reconciliation

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | POS net sales extracted from end-of-day register Z-reports, net of discounts and taxes. |
| Daily Sales Flash | Preliminary intra-day performance snapshot reporting ZREL net sales and void counts. |
| Void Count | Sum of cancelled transactions recorded in `receipt_voids` or `pos_voids_raw`. |
| Z-Report | POS terminal closure record stored in `pos_s04_z_reports` sealing register totals. |

## Bespoke Metrics & Formulas

- **Flash Net Sales**: Evaluated as `zrel_net_sales` per store; Store s04 threshold equals 817.99 (across estate range 699.58 to 1242.65).
- **Void Volume**: Evaluated as COUNT(`pos_voids_raw.ticket_id`); Store s04 threshold is strictly 0 voids for the flash run.
- **Tender Variance**: Calculated as `pos_s04_tenders.amount` total ($5,192.29 across 479 records) minus ticket gross ($4,941.68 across 510 tickets).
- **Average Item Revenue**: Evaluated as `pos_s04_ticket_items.amount` ($5,086.50) / ticket item volume (1174 records) = $4.33.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Finalized register Z-report revenue record | Yes |
| `VOID` | Cancelled line or ticket in `receipt_voids` | No |
| `OPEN` | Active register session in `register_sessions` | No |
| `CLOSED` | Balanced reconciliation in `register_reconciliations` | Yes |

## Reporting Caveats

- Store s04 flash captures 817.99 in `zrel_net_sales` with 0 voids, while store table `pos_s04_z_reports` contains 12 cumulative records spanning 2026-08-01 through 2026-08-06.
- Estate-level totals reflect 106 `receipt_voids` and 85 `pos_voids_raw`, but Store s04 flash reconciles with 0 void events.
- All 8 flash stores report zero voids (`void_count` = 0) with sales ranging from store 7 (699.58) to store 2 (1242.65).
- Operating metrics are locked at simulation timestamp 2026-08-07 15:30:00; unclosed register sessions are excluded from flash reconciliation.