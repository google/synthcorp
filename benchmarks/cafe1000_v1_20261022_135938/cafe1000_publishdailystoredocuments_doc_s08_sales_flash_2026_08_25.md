# Store s08 Daily Sales Flash & Reconciliation Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales finalized via register Z-reports, excluding tax and line voids. |
| Daily Sales Flash | Daily 8-store operational flash snapshot (`view_daily_sales_flash_summary_*`). |
| Void Count | Sum of voided line items or tickets recorded in `receipt_voids` and `pos_voids_raw`. |
| Register Reconciliation | Daily balancing of cash drawers against POS sales in `register_reconciliations`. |

## 2. Metrics

- **Store s08 Flash Net Sales** = `zrel_net_sales` for `store_id = 8`; evaluates to 861.49 against the 8-store daily total of 10,080.61.
- **Store Flash Void Count** = `void_count` from flash views; records 0 across all 8 stores in the daily flash snapshot.
- **Store s08 Average Ticket** = SUM(`gross_amount`) ÷ COUNT(`ticket_id`) from `pos_s08_tickets`; equals $11.22 across 2,132 tickets ($23,923.92 gross).
- **Tender-to-Sales Variance** = SUM(`pos_s08_tenders.amount`) ($25,498.98, 2,058 tenders) − SUM(`pos_s08_tickets.amount`) ($23,923.92, 2,132 tickets).

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released register Z-report revenue summary record. | Yes |
| `VOID` | Cancelled line or ticket from `receipt_voids` (372 rows). | No |
| `REFUND` | Post-tender reversal from `refunds` (48 rows, $352.00). | No |

## 4. Reporting Caveats

- Store s08 flash reports 861.49 net sales and 0 voids, supported by 48 historical Z-reports in `pos_s08_z_reports` (2026-08-01 to 2026-08-24).
- The daily sales flash aggregates stores 1 through 8; the remaining 18 locations in the 26-store estate report via `franchise_daily_sales_reports` (288 rows).
- Void log coverage diverges between staging and raw tiers: `receipt_voids` has 372 rows, `pos_voids_raw` has 334 rows, and `stg_pos_voids` has 0 rows.
- All register sessions and reconciliations operate in timezone `America/Los_Angeles` across 450 reconciliation records.