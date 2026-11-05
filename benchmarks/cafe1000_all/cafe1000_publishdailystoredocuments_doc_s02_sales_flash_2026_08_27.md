# Store s02 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue extracted from finalized POS register Z-reports after deductions and discounts. |
| Sales Flash | Immediate operational daily revenue extract aggregated across 8 network stores. |
| Void Count | Total count of voided transactions recorded during the operating day. |
| Register Reconciliation | Daily settlement matching physical drawer counts against POS system totals. |

## 2. Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`pos_s02_z_reports.net_sales`); Store 2 flash value is $1,950.34 (network total across 8 stores is $10,276.80).
- **Store Void Count** = COUNT(`receipt_voids.void_id`) WHERE `store_id = 2`; flash value is 0 voids.
- **Average Ticket Size** = SUM(`pos_s02_tickets.amount`) / COUNT(`pos_s02_tickets.ticket_id`); Store 2 cumulative benchmark is $11.51 ($38,227.84 across 3,320 tickets).
- **Tender-to-Sales Variance** = SUM(`pos_s02_tenders.amount`) − SUM(`pos_s02_tickets.amount`); cumulative tender amount is $40,619.82 across 3,209 records.

## 3. Status Encodings

| Stored value | Meaning | Counts toward flash |
| --- | --- | --- |
| `ZREL` | Z-report released and balanced at terminal close. | Yes |
| `COMP` | Completed ticket settled via approved tender. | Yes |
| `VOID` | Cancelled line or order logged in `pos_voids_raw`. | No |
| `REFUND` | Reversal entry logged in `refunds` (48 corporate rows). | No |

## 4. Reporting Caveats

- Store 2 flash net sales of $1,950.34 reflects single-day closing; cumulative period gross from `pos_s02_ticket_items` is $39,453.10 across 8,672 line items.
- Void count for Store 2 is 0 in the flash report; system-wide `receipt_voids` contain 400 entries.
- Cumulative tender volume for Store 2 ($40,619.82) exceeds ticket gross due to tip additions and fees.
- Register audits must match the 78 closed sessions in `pos_s02_z_reports` covering 2026-08-01 through 2026-08-26 against `register_reconciliations` (486 total corporate rows).