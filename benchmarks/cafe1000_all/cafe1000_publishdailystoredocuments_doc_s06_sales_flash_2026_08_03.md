# Store s06 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Z-Report Release reconciliation status for finalized register batch net sales. |
| Sales Flash | Immediate operational aggregate reporting preliminary net sales before GL posting. |
| POS Void | Annulled line item or transaction captured in `pos_voids_raw` or `receipt_voids`. |
| Register Reconciliation | End-of-session balancing recorded in `register_reconciliations` (54 rows total). |

## Metric Formulas

- **ZREL Net Sales** = SUM(`net_amount`) from POS Z-report summaries matching status `ZREL`; reads `pos_s06_z_reports` and `view_daily_sales_flash_summary_2026_08_03`. Store 6 reports $577.89.
- **Flash Void Count** = COUNT(`pos_voids_raw.void_id`) aggregated per store; evaluated at threshold 0 across stores 1 through 8 in the flash summary.
- **Average Ticket Gross** = SUM(`pos_s06_tickets.gross_amount`) / COUNT(`pos_s06_tickets.ticket_id`); evaluates to $8.80 ($1,495.70 across 170 tickets for store s06).

## Status Encodings

| Stored Value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Z-report released and reconciled daily net sales | Yes |
| `VOID` | Voided transaction item; excluded from net sales | No |

## Reporting Caveats

- Store 6 reported flash net sales of $577.89, the lowest of all 8 tracked stores (store 2 is highest at $1,061.89).
- Flash void count shows 0 for store 6 and all peers, despite 26 cumulative entries in `pos_voids_raw` and 46 in `receipt_voids`.
- POS Z-reports for store 6 (`pos_s06_z_reports`, 4 rows) span 2026-08-01 to 2026-08-02, whereas register reconciliations span through 2026-08-03.
- Store 6 tender collections ($1,588.28 across 162 records) exceed recorded ticket revenue ($1,495.70 across 170 records) due to unsettled batches.