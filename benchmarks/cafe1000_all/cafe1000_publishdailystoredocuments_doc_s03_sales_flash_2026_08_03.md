# Store s03 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL | Register Z-report reconciled net sales figure extracted from daily register close. |
| Sales Flash | Daily summary reporting store-level ZREL net revenue and register void volume. |
| Void Count | Sum of transaction cancellation events logged per store session (`void_count`). |

## 2. Bespoke Metric Formulas

- **ZREL Net Sales**: Sum of register Z-report net sales lines (`zrel_net_sales`). Store 3 evaluates to 899.69.
- **Void Count**: Total transaction voids (`receipt_voids` or `void_count`). Store 3 evaluates to 0 in flash.
- **Ticket Gross Total**: SUM(`pos_s03_tickets.amount`); Store s03 posts $1,559.00 across 162 records (average ticket $9.62).
- **Tender Gross Total**: SUM(`pos_s03_tenders.amount`); Store s03 posts $1,675.56 across 158 records (average ticket $10.60).

## 3. Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Reconciled register Z-report total | Yes |
| `VOID` | Cancelled register ticket or line item | No |

## 4. Reporting Caveats

- Store s03 flash reports $899.69 net sales and 0 voids; raw register tickets in `pos_s03_tickets` record $1,559.00 across 162 tickets.
- Store s03 Z-reports (`pos_s03_z_reports`) comprise 4 records spanning 2026-08-01 to 2026-08-02.
- Across stores 1 through 8, flash net sales range from $577.89 (store 6) to $1,061.89 (store 2), with all 8 stores reporting 0 voids in this flash snapshot.
- System-wide tables contain 46 `receipt_voids` and 26 `pos_voids_raw` across 54 `register_reconciliations` that settle outside the flash extraction window.