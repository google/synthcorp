# Store s03 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Released net sales total reported on register Z-reports after item discounts. |
| Flash Void Count | Total voided tickets logged on the flash business date (`void_count`). |
| Daily Flash | Preliminary EOD sales summary snapshot per store before GL reconciliation. |
| Store s03 | Retail location mapped to `store_id = 3` in `dim_store` and POS tables. |

## 2. Metrics

- **ZREL Net Sales** = SUM(`net_amount`) from POS Z-reports; Store s03 daily flash equals $954.04 (network 8-store total: $9,230.98 across stores 1–8).
- **Void Count** = COUNT(`pos_voids_raw.ticket_id`) per store-day; Store s03 daily flash value is 0.
- **Store s03 Ticket Average** = SUM(`pos_s03_tickets.total_amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`); cumulative benchmark is $10.74 ($15,638.84 across 1,456 tickets).
- **Store s03 Tender Capture** = SUM(`pos_s03_tenders.amount`); cumulative operational total is $16,612.62 across 1,404 tender records.

## 3. Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | POS Z-report released sales record | Yes |
| `VOID` | Cancelled order in `receipt_voids` (286 total system rows) | No |
| `REFUND` | Customer refund in `refunds` (32 total rows, $168.00 gross) | No |

## 4. Reporting Caveats

- Daily flash table `view_daily_sales_flash_summary_YYYY_MM_DD` outputs exactly 8 store rows per date covering stores 1 through 8.
- Store s03 (`store_id = 3`) records $954.04 in `zrel_net_sales` with 0 voids; all 8 reporting stores reflect `void_count = 0` on the flash run.
- `pos_s03_z_reports` contains 36 sessions spanning 2026-08-01 through 2026-08-18 (2 register closing reports per day).
- Cumulative tender gross ($16,612.62) exceeds ticket gross ($15,638.84) due to non-sales collections and tips recorded in `pos_s03_tenders`.