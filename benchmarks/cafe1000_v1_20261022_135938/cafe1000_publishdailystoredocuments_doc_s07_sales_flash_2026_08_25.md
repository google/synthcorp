# Store s07 Daily Sales Flash & Revenue Reconciliation

Operational reference for daily revenue flash reporting, ZREL net sales, void tracking, and POS reconciliation across store networks.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Revenue realized from finalized receipts excluding tax, discounts, and item voids. |
| Void Count | Total line or ticket cancellations recorded in `receipt_voids` or `pos_voids_raw`. |
| Daily Sales Flash | Rapid intraday snapshot derived from `view_daily_sales_flash_summary_*` across stores 1 through 8. |
| Z-Report | POS end-of-day register closing batch logged in `pos_z_reports` (408 records, $209,595.58 total). |

## 2. Bespoke Metrics & Store Flash Values

- **Flash Net Sales**: SUM(`zrel_net_sales`) aggregated per store.
  - Store 1: $1,617.31 (voids: 0)
  - Store 2: $1,756.16 (voids: 0)
  - Store 3: $1,125.74 (voids: 0)
  - Store 4: $1,274.47 (voids: 0)
  - Store 5: $1,181.91 (voids: 0)
  - Store 6: $1,117.64 (voids: 0)
  - Store 7 (`s07`): $1,145.89 (voids: 0)
  - Store 8: $861.49 (voids: 0)
- **POS Ticket Item Line Average**: SUM(`pos_ticket_items_raw.amount`) ÷ COUNT(`pos_ticket_items_raw`) = $4.54 over 44,754 records.
- **Store s07 Register Sales**: `pos_s07_tickets` generated $22,920.71 across 2,023 tickets (avg ticket $11.33); tender total $24,362.55 across 1,949 tenders.
- **Franchise Daily Sales Average**: SUM(`franchise_daily_sales_reports.amount`) ÷ COUNT(*) = $58.01 across 288 reports ($16,708.00 total).

## 3. Status Code Encodings & Register Entities

| Stored Value / Code | Meaning | Counts Toward Net Sales |
| --- | --- | --- |
| `ZREL` | Standard released revenue transaction | Yes |
| `receipt_voids` | Cancelled pre-tender or line reversal (372 rows) | No |
| `pos_voids_raw` | Raw unverified POS register void events (334 rows) | No |
| `refunds` | Settled transaction post-tender return (48 rows, $352.00) | Deducted |

## 4. Reporting Caveats

- All 8 flash summary stores reported a `void_count` of 0 on the daily flash snapshot despite system-wide `receipt_voids` (372 records).
- Store `s07` total tickets (2,023) exceed tender count (1,949), reflecting split tenders or multi-line consolidations.
- `int_cash_variances` across 306 reconciliations net to -$29.00; do not blend POS raw drawer figures with QBO journal balances without reconciliation adjustments.
- Do not combine `fct_receipts` ($360,698.52) directly with unmigrated legacy ticket tables (`bb_tbl_ticket`, 14,156 rows) to avoid double counting.