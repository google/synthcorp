# Store s05 Shift Handover Reference Note

Operational window: 2026-08-01 to 2026-08-19 15:30:00 (America/Los_Angeles). Store s05 cumulative: 1,516 tickets, 3,693 item rows, 1,465 tenders, and 36 closed Z-reports.

## 1. Handover Terminology

| Term | Definition |
| --- | --- |
| Register Session | Single shift terminal allocation recorded in `register_sessions`. |
| Drawer Count | Physical cash audit recorded in `cash_drawer_counts` at midday handover. |
| Z-Report | Finalized end-of-shift register summary stored in `pos_s05_z_reports`. |
| Shift Template | Scheduled coverage block starting at 05:30 (morning) or 13:00 (midday). |

## 2. Metric Formulas and Thresholds

- **Ticket Gross Total** = SUM(`ticket_total`) from `pos_s05_tickets`; store s05 achieved $16,196.37 across 1,516 tickets (average $10.68).
- **Tender Volume Total** = SUM(`amount`) from `pos_s05_tenders`; store s05 logged $17,149.53 across 1,465 records (average $11.71).
- **Line Item Revenue** = SUM(`extended_amount`) from `pos_s05_ticket_items`; store s05 logged $16,633.05 across 3,693 lines (average $4.50).
- **Drawer Variance** = `counted_amount` − `expected_amount` from `cash_drawer_counts`; variances exceeding ±$5.00 trigger manager review (chain total `int_cash_variances` is -$23.00 over 198 rows).

## 3. Status Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `OPEN` | Active register session currently taking orders. | Yes |
| `CLOSED` | Register session ended; awaiting drawer count. | Yes |
| `RECONCILED` | Session verified against `register_reconciliations`. | Yes |
| `VOID` | Voided transaction logged in raw void events. | No |

## 4. Reporting Caveats

- `pos_s05_z_reports` contains 36 completed records from 2026-08-01 through 2026-08-18; 2026-08-19 midday sessions remain unfinalized at the 15:30:00 simulation point.
- Tender total ($17,149.53) exceeds ticket gross ($16,196.37) due to tip line processing and card over-authorizations.
- Scheduled shifts originate from templates configured between 05:30 and 13:00; time clock punches cross into the next shift during handover.
- Do not mix store s05 POS raw extracts (`pos_s05_tickets`) with consolidated marts (`rpt_daily_sales_by_store`) before end-of-day batch sync completes.