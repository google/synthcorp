# Store Daily Sales Flash & Reconciliation Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Register Z-report released net sales total after line discounts and item voids. |
| Daily Sales Flash | Daily automated snapshot of store sales sourced from `view_daily_sales_flash_summary_YYYY_MM_DD`. |
| Register Reconciliation | Shift-end reconciliation in `register_reconciliations` comparing drawer counts against terminal tender totals. |
| Transaction Void | Pre-settlement cancellation captured in `receipt_voids` and `pos_voids_raw`. |

## 2. Metrics & Bespoke Formulas

- **Store s01 ZREL Net Sales**: Reads `zrel_net_sales`; Store 1 evaluates to $1,327.84.
- **Store Flash Void Count**: Reads `void_count`; evaluates to 0 for each store in the current flash payload.
- **Combined Flash Net Sales (Stores 1–8)**: SUM(`zrel_net_sales`) across stores 1 through 8 = $6,679.72 (Store 1: $1,327.84; Store 2: $1,048.90; Store 3: $663.27; Store 4: $860.96; Store 5: $796.30; Store 6: $582.89; Store 7: $744.50; Store 8: $655.06).
- **Z-Report Tender Variance**: Difference between tender volume in `pos_s01_tenders` ($6,422.80 gross across 624 rows) and ticket revenue in `pos_s01_tickets` ($6,037.62 gross across 645 rows).

## 3. Status Encodings

| Stored value | Meaning | Counts toward flash net sales |
| --- | --- | --- |
| `ZREL` | Released register sales summary on terminal Z-report | Yes |
| `VOID` | Cancelled pre-tender line/ticket in `receipt_voids` (90 total rows) | No |
| `REFUND` | Post-tender reversal in `refunds` (8 rows, $24.00 total) | Deducted |

## 4. Reporting Caveats

- Daily flash reporting reflects 8 distinct operational stores (`store_id` 1 through 8), while the full enterprise portfolio contains 20 stores.
- The flash payload reports 0 voids at pull time, but cumulative database logs record 70 raw voids in `pos_voids_raw` and 90 voids in `receipt_voids`.
- Store s01 pos detail logs aggregate 645 tickets, 1,434 ticket items ($6,200.75 gross), and 15 Z-reports across the 2026-08-01 to 2026-08-05 window.
- Register audit checks map 1:1 across 108 `register_reconciliations`, 108 `cash_drawer_counts`, and 108 `register_sessions`.