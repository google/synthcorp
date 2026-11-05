# Store s02 Daily Sales Flash Reference

Operational revenue flash reporting for Store 2 (s02) and peer stores 1–8, tracking released Z-report sales (`zrel_net_sales`), void counts, and POS reconciliations.

## 1. Business Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales finalized and released via register Z-reports, net of tax and immediate voids. |
| Daily Sales Flash | Fast-closing sales summary generated per store day across corporate units (stores 1–8). |
| Void Count | Total canceled or aborted transactions recorded prior to drawer settlement. |
| Z-Report | Final end-of-day register reconciliation record locking session sales totals. |

## 2. Bespoke Formulas and Thresholds

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from daily flash views. Store 2 evaluates to $1,756.16 (network total $10,079.91 across stores 1–8).
- **Store Flash Void Count** = SUM(`void_count`) per store; flash benchmark requires `void_count = 0` for Store s02.
- **Tender Variance** = SUM(`pos_s02_tenders.amount`) − SUM(`pos_s02_tickets.total_amount`). Baseline operational volume: 2,965 tenders ($36,906.78) versus 3,071 tickets ($34,754.69).
- **Average Ticket Size** = SUM(`pos_s02_tickets.total_amount`) ÷ COUNT(`pos_s02_tickets.ticket_id`). Store s02 historical mean is $11.32.

## 3. Status Encodings

| Stored value | Meaning | Counts toward flash |
| --- | --- | --- |
| `ZREL` | Z-Report Released; closed session register net sales | Yes |
| `VOID` | Aborted ticket recorded in `receipt_voids` (372 rows) or `pos_voids_raw` (334 rows) | No |
| `COMP` | Zero-dollar complimentary item logged in `int_voids_and_comps` | No |
| `CLOSED` | Balanced session in `register_reconciliations` (450 rows) | Yes |

## 4. Reporting Caveats

- Flash summary views (`view_daily_sales_flash_summary_*`) publish exactly 8 store rows per reporting date (stores 1 through 8).
- Store s02 has 72 historical `pos_s02_z_reports` covering 2026-08-01 through 2026-08-24; missing sessions drop out of automated flash aggregates.
- Total tender gross ($36,906.78 across 2,965 rows) exceeds ticket gross ($34,754.69 across 3,071 rows) due to tips and split payments.
- Unreconciled registers or open sessions in `register_sessions` (456 total rows) are excluded from ZREL totals until reconciled.