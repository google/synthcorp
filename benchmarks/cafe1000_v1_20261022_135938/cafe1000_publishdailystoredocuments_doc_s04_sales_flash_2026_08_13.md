# Store s04 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Recognized net sales released from POS register closures (`pos_z_reports`) excluding tax and pre-settlement voids. |
| Daily Sales Flash | Operational snapshot of same-day register performance across stores 1–8 (`view_daily_sales_flash_summary_*`). |
| Register Reconciliation | Daily balancing of cash drawers against tender logs (`register_reconciliations`, 234 system rows). |
| Void Count | Total count of voided line items or transactions cancelled prior to tender release (`receipt_voids`, `pos_voids_raw`). |

## 2. Bespoke Metrics & Formulas

- **ZREL Net Sales**: Stored directly as `zrel_net_sales`; for Store s04 (`store_id = 4`), the daily flash figure is exactly 790.94.
- **Void Count**: Total voided lines calculated as COUNT(`receipt_voids.id`); Store s04 daily flash value is 0 (network total: 195 rows).
- **Average Ticket**: Calculated as SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s04_tickets`; Store s04 executed 1,048 tickets totaling $10,835.81 (average ticket $10.34).
- **Tender Realization**: Calculated as SUM(`pos_s04_tenders.tender_amount`); Store s04 recorded 994 tender rows totaling $11,419.71 across 24 Z-reports.

## 3. Status Encodings

| Stored Value | Meaning | Counts in Sales Flash |
| --- | --- | --- |
| `ZREL` | Z-Report Released; closed register totals published to reporting. | Yes |
| `ACTIVE_L2` | Active Level-2 reconciled shift session. | Yes |
| `VOID` | Cancelled order line before tender completion (169 rows in `pos_voids_raw`). | No |
| `REFUND` | Post-tender reversal (24 rows in `refunds` totaling $104.00). | No |

## 4. Reporting Caveats

- In the 8-store daily flash report, Store s04 (`store_id = 4`) has the lowest net revenue at 790.94 (Store 1 highest at 1310.31; all 8 stores report `void_count = 0`).
- Store s04 register records cover 24 `pos_s04_z_reports` between 2026-08-01 and 2026-08-12; the current simulation timestamp is 2026-08-13 15:30:00.
- Daily flash views (`view_daily_sales_flash_summary_2026_08_01` through `2026_08_13`) evaluate exactly 8 store rows per date partition.
- `pos_s04_ticket_items` contains 2,503 items totaling $11,149.90, exceeding ticket total revenue due to pre-discount catalog line pricing.