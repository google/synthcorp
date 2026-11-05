# Store s01 Daily Sales Flash Reference

Operational revenue flash covers 8 monitored stores, tracking daily ZREL net sales, transaction voids, and register reconciliation status across the POS network.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Flash Sales | Unaudited intraday net revenue derived directly from register Z-reports. |
| ZREL | POS transaction status indicating a finalized, revenue-recognized sale line. |
| Ticket Void | Line item or transaction cancelled prior to tender completion (`void_count`). |
| Register Reconciliation | Session closing balancing cash drawer counts against recorded tender amounts. |

## 2. Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`pos_ticket_items_raw.amount`) − SUM(`pos_discounts_raw.amount`) for transactions finalized under `pos_z_reports`. Store s01 flash totals $1,000.70.
- **Store Flash Void Count** = COUNT(`pos_voids_raw.id`) mapped by `store_id`. Flash snapshot indicates 0 voids across stores 1 through 8.
- **Register Tender Discrepancy** = SUM(`register_reconciliations.actual_amount`) − SUM(`register_reconciliations.expected_amount`); 54 reconciliation events recorded across 18 active registers.
- **Gross Ticket Value** = SUM(`pos_s01_tickets.gross_total`) over 278 tickets ($2,669.83 total, average $9.60 per ticket).

## 3. Store Sales Flash Performance

| Store ID | Stored ZREL Net Sales | Flash Void Count | Counts Toward Flash Revenue |
| --- | --- | --- | --- |
| 1 (`pos_s01`) | $1,000.70 | 0 | Yes |
| 2 (`pos_s02`) | $1,061.89 | 0 | Yes |
| 3 (`pos_s03`) | $899.69 | 0 | Yes |
| 4 (`pos_s04`) | $804.38 | 0 | Yes |
| 5 (`pos_s05`) | $771.10 | 0 | Yes |
| 6 (`pos_s06`) | $577.89 | 0 | Yes |
| 7 (`pos_s07`) | $701.98 | 0 | Yes |
| 8 (`pos_s08`) | $815.02 | 0 | Yes |

## 4. Reporting Caveats

- Flash figures reflect snapshot views (`view_daily_sales_flash_summary_2026_08_01` to `2026_08_03`) and exclude post-close accounting adjustments.
- Void counts in daily flash show 0 despite 46 overall system `receipt_voids` and 26 `pos_voids_raw` records; queries must specify date windows to avoid undercounting historical voids.
- Store s01 tenders ($2,856.62 over 271 records) exceed raw ticket net sales ($2,669.83 over 278 tickets) due to tips and sales tax collections.
- Online orders (640 records) and third-party delivery dispatch (DoorDash: 156, UberEats: 161) settle externally and are excluded from POS register flash reconciliations.