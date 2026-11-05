# Store s02 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| `ZREL` | Z-Report reconciled daily net sales figure extracted for flash revenue reporting. |
| Flash Summary | Daily snapshot across stores 1 through 8 generated in `view_daily_sales_flash_summary_YYYY_MM_DD`. |
| Void Count | Count of pre-tender voided ticket records (`void_count`) from POS streams. |
| Register Reconciliation | Daily balancing entry in `register_reconciliations` matching cash and tender aggregates. |

## 2. Bespoke Metrics & Formulas

- **ZREL Net Sales** = Flash net sales total reported per store; Store 2 evaluates to $1,242.65 (highest among all 8 stores; range: $699.58 to $1,242.65).
- **Total Void Count** = SUM(`void_count`); evaluates to 0 across all active stores in the flash report.
- **Tender Realization** = SUM(`amount`) from `pos_s02_tenders` ($6,858.63 across 715 records) reconciled against 18 `pos_s02_z_reports`.
- **Ticket Item Average** = SUM(`amount`) ÷ COUNT(`item_id`) from `pos_s02_ticket_items` ($6,677.75 across 1,554 records = $4.30).

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Revenue |
| --- | --- | --- |
| `ZREL` | Standard released net sales on Z-report. | Yes |
| `receipt_voids` | Voided POS transactions (106 global rows). | No |
| `refunds` | Processed customer refunds (8 global rows, $24.00 total). | No |

## 4. Reporting Caveats

- `pos_s02_z_reports` covers 2026-08-01 through 2026-08-06 (18 records), whereas global `register_reconciliations` contains 126 records extending through 2026-08-07.
- Flash `void_count` is 0 for all stores (store_id 1–8) despite 85 historical records logged in `pos_voids_raw`.
- Store 2 flash revenue ($1,242.65) exceeds Store 1 ($1,197.95) and Store 8 ($1,085.01), with Store 7 posting the lowest flash total ($699.58).
- Flash summary views produce exactly 8 rows per calendar date from 2026-08-01 to 2026-08-07.