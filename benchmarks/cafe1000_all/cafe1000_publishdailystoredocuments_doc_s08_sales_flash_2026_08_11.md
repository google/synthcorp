# Store s08 Daily Sales Flash & Revenue Reconciliation

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Released net sales derived from closed register Z-reports (`pos_z_reports`). |
| Daily Sales Flash | Preliminary operational revenue snapshot compiled before final register reconciliation. |
| Void Count | Total invalidated transactions recorded in `receipt_voids` and `pos_voids_raw`. |

## Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`pos_z_reports.gross_sales`) − SUM(`pos_discounts_raw.amount`) − SUM(`refunds.amount`); Store s08 flash equals 1011.83.
- **Void Count** = COUNT(`receipt_voids.void_id`) for target `store_id`; s08 threshold is 0.
- **Flash Average Ticket** = SUM(`pos_s08_tickets.gross_amount`) ÷ COUNT(`pos_s08_tickets.ticket_id`); baseline is $9.79 across 878 tickets ($8,591.49 gross).
- **Register Variance** = SUM(`cash_drawer_counts.actual_amount`) − SUM(`register_reconciliations.expected_amount`).

## Status Code Encodings

| Stored value | Meaning | Counts toward sales flash |
| --- | --- | --- |
| `ZREL` | Register Z-report released and posted | Yes |
| `VOID` | Voided line or whole transaction before settlement | No |
| `REFUND` | Post-tender refund reversal (16 global rows, $72.00) | No |

## Reporting Caveats

- Store s08 reports 1011.83 in `zrel_net_sales` with 0 voids; network flash across stores 1–8 totals $9,119.95.
- Store s08 historical activity (`pos_s08_z_reports`) encompasses 20 reports between 2026-08-01 and 2026-08-10, totaling 878 tickets and 850 tenders ($9,180.97).
- `view_daily_sales_flash_summary_2026_08_11` tracks 8 stores; void counts reflect 0 across all 8 stores in the active flash view.
- Flash figures reflect preliminary POS extractions prior to the 198 `register_reconciliations` end-of-day balances being finalized.