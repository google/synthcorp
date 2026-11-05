# Store s07 Daily Sales Flash Reference

Operational revenue flash benchmark covering stores 1 through 8, focusing on Store s07 (`store_id = 7`) POS performance and reconciliation against register sessions.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales recognized from completed register sessions and POS tickets, excluding voids. |
| Total Void Count | Sum of invalidated line items or voided tickets (`pos_voids_raw` / `receipt_voids`). |
| POS Z-Report | End-of-day register closure report stored in `pos_s07_z_reports` / `pos_z_reports`. |
| Tender Reconciliation | Variance check between `pos_s07_tenders` settlement total and physical drawer count. |

## 2. Bespoke Formulas & Store Benchmarks

- **Store Daily Flash Revenue**: SUM(`pos_ticket_items_raw.price`) less promotional discounts for completed tickets.
- **Store s07 Daily Flash Net Sales**: Exactly $1,119.40 across 0 voids (`void_count = 0`).
- **Store Flash Net Sales Benchmark (Stores 1–8)**:
  - Store 1: $1,342.35 (0 voids)
  - Store 2: $1,256.91 (0 voids)
  - Store 3: $913.71 (0 voids)
  - Store 4: $1,046.34 (0 voids)
  - Store 5: $1,073.57 (0 voids)
  - Store 6: $997.60 (0 voids)
  - Store 7: $1,119.40 (0 voids)
  - Store 8: $1,061.94 (0 voids)
- **Void Rate Threshold**: `void_count` / total tickets. Must equal 0.00% for clean flash sign-off.

## 3. Status & Register Encodings

| Stored Value | Meaning | Counts Toward Flash Sales |
| --- | --- | --- |
| `ZREL` | Final sales release line item on closed register sessions. | Yes |
| `COMP` | Complimentary item; zero-priced line recorded in `int_voids_and_comps`. | No |
| `VOID` | Cancelled order line in `receipt_voids` (240 total across chain). | No |
| `REFUND` | Settled return recorded in `refunds` (32 transactions, $168.00). | No |

## 4. Reporting Caveats

- Store s07 raw registers log 1,241 tickets ($12,992.95 gross), 2,980 line items ($13,387.50), and 1,196 tenders ($13,808.73) across 30 Z-reports (2026-08-01 to 2026-08-15).
- Flash tables `view_daily_sales_flash_summary_YYYY_MM_DD` hold exactly 8 store rows per date partition.
- Chain-wide tender totals in `pos_tenders` equal $119,455.11 across 10,330 records matching `pos_z_reports` gross total ($119,455.11).
- Unreconciled card variances map directly to `int_cash_variances` (144 rows, net -$6.00).