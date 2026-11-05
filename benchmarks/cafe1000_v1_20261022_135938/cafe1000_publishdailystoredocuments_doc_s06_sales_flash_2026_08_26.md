# Store s06 Daily Sales Flash & Revenue Reconciliation

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net daily register revenue from finalized transactions excluding voids and sales tax. |
| Void Count | Sum of voided transaction records logged in `receipt_voids` or POS void event logs. |
| Daily Sales Flash | Preliminary intra-day performance snapshot across corporate stores 1 through 8 (`view_daily_sales_flash_summary_2026_08_26`). |

## 2. Bespoke Metric Formulas & Baselines

- **ZREL Net Sales** = `SUM(line_amount)` for released items; Store 6 flash posts $964.70 against an 8-store daily total of $10,232.84 (Store 1: $1,984.69, Store 2: $1,665.94, Store 3: $1,088.09, Store 4: $1,021.42, Store 5: $1,302.89, Store 6: $964.70, Store 7: $1,197.75, Store 8: $1,007.36).
- **Void Count** = `COUNT(void_id)` from `receipt_voids` / `pos_voids_raw`; all 8 flash stores report `void_count = 0` on the flash reporting date.
- **Store Average Ticket** = `SUM(total_amount)` ÷ `COUNT(ticket_id)` from `pos_s06_tickets`; Store 6 lifetime operational benchmark is $11.70 ($24,455.19 across 2,091 tickets).
- **Item Average Gross** = `SUM(extended_price)` ÷ `COUNT(item_id)` from `pos_s06_ticket_items`; Store 6 baseline is $4.55 ($25,178.90 across 5,537 line items).

## 3. Status Code Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Released net sales transaction ready for ledger transmission | Yes |
| `VOID` | Cancelled pre-tender or post-tender transaction | No |
| `REFUND` | Settled return transaction logged in `refunds` (48 rows, $352.00) | No (Deduction) |

## 4. Reporting Caveats

- Flash summary views (`view_daily_sales_flash_summary_*`) cover only 8 corporate units; franchise units report separately in `franchise_daily_sales_reports` (300 records, $17,376.00).
- In `pos_s06_tenders`, gross collected tenders ($26,056.09 across 2,021 lines) exceed ticket totals ($24,455.19) due to tip line items and payment gateway fees.
- Store 6 contains 50 Z-reports (`pos_s06_z_reports`) through 2026-08-25; flash numbers reflect intra-day register sessions before final end-of-day register balancing.