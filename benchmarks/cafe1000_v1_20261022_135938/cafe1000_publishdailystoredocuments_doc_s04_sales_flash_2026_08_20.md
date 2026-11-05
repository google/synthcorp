# Store s04 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue recognized from finalized register sales tickets excluding tax and post-discount voids. |
| Daily Sales Flash | Preliminary end-of-day register snapshot reporting store net sales and operational void counts. |
| Void Count | Total count of voided line items or tickets recorded before tender settlement. |
| Z-Report Reconciliation | Register reconciliation closing report comparing drawer cash against POS totals (`pos_z_reports`). |

## Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`pos_ticket_items_raw.line_total`) − SUM(`pos_discounts_raw.discount_amount`) for tickets marked `ZREL`. Store s04 (store_id = 4) flash benchmark is $1,182.83.
- **Total Void Count** = COUNT(`pos_voids_raw.void_id`) per register session; Store s04 flash count is exactly 0.
- **Drawer Cash Variance** = SUM(`cash_drawer_counts.actual_amount`) − SUM(`register_reconciliations.expected_amount`); variance threshold is $0.00.
- **Flash Ticket Average** = SUM(`pos_s04_tickets.gross_amount`) ÷ COUNT(`pos_s04_tickets.ticket_id`); Store s04 historical baseline is $10.84 across 1,580 tickets.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Valid completed revenue ticket; released to financial reporting | Yes |
| `VOID` | Cancelled line or aborted ticket prior to payment | No |
| `REFUND` | Customer refund post-settlement (40 records system-wide) | No |

## Reporting Caveats

- Store s04 reports $1,182.83 ZREL net sales and 0 voids; network store flash totals across all 8 reporting units sum to $11,112.92.
- Store s04 operates 38 Z-reports (`pos_s04_z_reports`) and 1,511 tender records (`pos_s04_tenders`) for 2026-08-01 through 2026-08-19.
- POS synchronization issues logged in `pos_sync_errors` (9 rows system-wide) must be resolved before finalizing daily register reconciliation figures.
- Unreconciled card settlements (`cardproc_batches`, 160 batches) do not adjust ZREL flash net sales retrospectively.