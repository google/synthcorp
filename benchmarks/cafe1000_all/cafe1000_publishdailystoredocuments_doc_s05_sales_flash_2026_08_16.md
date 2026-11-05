# Store s05 Daily Sales Flash Reference

Store s05 (`store_id = 5`) daily revenue flash reporting covers Z-report release net sales, void transactions, and register session reconciliations.

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue extracted from POS register closure Z-reports, net of discounts and excluding voids. |
| Daily Sales Flash | Daily summary table (`view_daily_sales_flash_summary_*`) tracking store-level revenue and void volume. |
| Void Count | Sum of voided transaction records logged in POS journals prior to end-of-day register closure. |
| Z-Report | POS terminal closure record logged in `pos_s05_z_reports` and `pos_z_reports`. |

## Bespoke Metrics

- **Flash ZREL Net Sales** = SUM(`pos_s05_tickets.total_amount`) where status qualifies for `ZREL`; evaluates to $1,073.57 for Store s05 on the flash reporting date (cumulative $13,159.56 across 1,259 tickets).
- **Void Count** = COUNT(`pos_voids_raw.ticket_id`) or `receipt_voids`; evaluates to 0 voids for Store s05 during the daily flash snapshot.
- **Average Ticket** = `pos_s05_tickets.total_amount` ÷ COUNT(`pos_s05_tickets.ticket_id`), averaging $10.45 across the operational window (2026-08-01 to 2026-08-15).
- **Tender Variance** = SUM(`pos_s05_tenders.amount`) − SUM(`pos_s05_tickets.total_amount`), reading $13,891.55 against $13,159.56 across 1,214 tender lines.

## Status Encodings

| Stored value | Meaning | Counts toward sales flash |
| --- | --- | --- |
| `ZREL` | Z-Report Released; net sales accepted for daily flash reporting. | Yes |
| `CLOSED` | Terminal shift closed in `pos_s05_z_reports` (30 store records). | Yes |
| `VOID` | Cancelled pre-tender transaction line logged in `pos_voids_raw`. | No |

## Reporting Caveats

- In the 8-store flash comparison, Store s05 generated $1,073.57 in ZREL net sales with 0 voids, ranking against peer stores ranging from $913.71 (Store 3) to $1,342.35 (Store 1).
- `pos_s05_z_reports` contains 30 records spanning 2026-08-01 to 2026-08-15; unclosed sessions do not roll into flash views.
- Tenders total $13,891.55 over 1,214 records, while tickets total $13,159.56 over 1,259 records due to split tenders and tip differentials.
- Back-office ticket exports in `bb_bb05_ticket_export` record 21 rows totaling $235.50 on 2026-08-15 and must not be double-counted with POS tickets.