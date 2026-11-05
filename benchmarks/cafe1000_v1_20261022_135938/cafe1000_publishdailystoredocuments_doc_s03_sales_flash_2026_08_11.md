# Store s03 Daily Sales Flash Reference

Operational flash metrics and register reconciliation rules for store s03 (`store_id = 3`) within the 8-store daily reporting network.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue released from POS register sessions after applying promotions, discounts, and item returns. |
| Total Void Count | Quantity of fully voided tickets recorded in `pos_voids_raw` or `receipt_voids` for the business date. |
| Z-Report | Terminal end-of-day register tape summary recorded in `pos_s03_z_reports` reconciling tenders to drawer totals. |
| Flash Summary | Daily snapshot table (`view_daily_sales_flash_summary_%`) tracking 8 store units per operational day. |

## 2. Metric Formulas

- **Store Net Sales** = SUM(`pos_s03_ticket_items.amount`) minus item discounts; Store s03 flash reports exactly $1,111.10 against an 8-store network total.
- **Void Ticket Count** = COUNT(`pos_voids_raw.ticket_id`) filterable by store; Store s03 flash records 0 voids.
- **Tender Reconciliation Variance** = SUM(`pos_s03_tenders.amount`) − SUM(`pos_s03_z_reports.total_amount`); Store s03 cumulative tenders total $8,472.67 across 770 records.
- **Average Ticket Size** = SUM(`pos_s03_tickets.amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`); cumulative store s03 performance is $9.93 across 802 tickets ($7,966.76 total).

## 3. Status and Category Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released register sales transaction cleared for financial reporting. | Yes |
| `VOID` | Voided transaction pre- or post-tender logged in `receipt_voids`. | No |
| `ACTIVE_L2` | Active register session under reconciliation in `register_sessions`. | No |

## 4. Reporting Caveats

- Flash summary tables (`view_daily_sales_flash_summary_2026_08_01` through `view_daily_sales_flash_summary_2026_08_11`) hold exactly 8 store rows per date partition.
- `pos_s03_z_reports` spans 20 records across 2026-08-01 to 2026-08-10; all 8 reporting stores recorded 0 voids in the daily flash snapshot.
- Store s03 ticket item counts (`pos_s03_ticket_items`: 1,873 rows, $8,214.25 gross) exclude line-level modifiers stored separately in unified POS tables.
- Register reconciliations (`register_reconciliations`: 198 total rows across stores) require matched cash drawer counts before posting to general ledger journals.