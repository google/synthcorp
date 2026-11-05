# Store s05 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Daily Sales Flash | Preliminary close-of-day revenue extraction reporting store-level Z-report sales. |
| ZREL Net Sales | Released net sales total settled via register Z-reports, net of voids and item discounts. |
| Total Void Count | Count of voided ticket items logged per store session (`void_count`). |
| Register Reconciliation | Day-end verification matching tender totals against register session records. |

## 2. Metric Formulas

- **ZREL Net Sales** = SUM(`zrel_net_sales`) by `store_id`; Store 5 records 955.50 against the 8-store flash aggregate of 8,815.75.
- **Void Count** = SUM(`void_count`); registers 0 across all 8 reporting stores in the daily flash snapshot.
- **Ticket Item Revenue** = SUM(`gross_amount`) from `pos_s05_ticket_items` ($7,529.35 across 1,728 items).
- **Tender Realization** = SUM(`tender_amount`) from `pos_s05_tenders` ($7,716.04 across 723 rows).

## 3. Status Encodings

| Stored Value | Meaning | Counts in Flash Net Sales |
| --- | --- | --- |
| `ZREL` | Register release status finalized upon Z-report closeout | Yes |
| `VOID` | Item or ticket transaction voided prior to tender release | No |

## 4. Reporting Caveats

- Store 5 daily flash reports $955.50 and 0 voids, while cumulative `pos_s05_tickets` contains 752 records totaling $7,321.97.
- Flash figures reflect snapshot dates; full store reconciliation relies on 18 rows in `pos_s05_z_reports` (2026-08-01 through 2026-08-09).
- Total system-wide void logs (`receipt_voids`: 151 rows; `pos_voids_raw`: 131 rows) must be queried independently for shift audit discrepancies.
- Register session counts (`register_reconciliations`: 180 rows) close independently of delivery partner settlement lines.