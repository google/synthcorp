# Store s05 Daily Sales Flash Reference

Operational metrics and business rules for Store s05 daily sales flash reports and register reconciliations.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue extracted from daily register closing reports (`pos_s05_z_reports`). |
| Daily Sales Flash | Daily snapshot across stores 1–8 stored in `view_daily_sales_flash_summary_*`. |
| Void Count | Sum of canceled line items or aborted tickets recorded in `pos_voids_raw`. |
| Register Reconciliation | Daily settlement audit comparing drawer counts to POS transactions (`register_reconciliations`). |

## 2. Bespoke Formulas & Thresholds

- **Flash Net Sales** = `SUM(zrel_net_sales)` from `view_daily_sales_flash_summary_*`. Store 5 reports $1,302.89 out of an 8-store flash total of $10,232.84.
- **Void Count** = `COUNT(void_count)` from POS flash extracts; reported as 0 across all 8 active stores in current flash snapshots.
- **Store 5 Ticket Average** = Total gross ticket revenue ($24,865.93) ÷ ticket volume (`pos_s05_tickets`: 2,146 tickets) = $11.59 per ticket.
- **Store 5 Item Average** = Total item revenue ($25,552.85) ÷ line item volume (`pos_s05_ticket_items`: 5,607 items) = $4.56 per item.

## 3. Status Encodings

| Stored Code | Meaning | Counts in Net Sales Flash |
| --- | --- | --- |
| `ZREL` | Released register Z-report summary totals | Yes |
| `VOID` | Cancelled line or aborted ticket (`pos_voids_raw`) | No |
| `POSTED` | Settled register session reconciliation (`register_reconciliations`) | No |
| `CLOSED` | Completed register operational window (`register_sessions`) | Yes |

## 4. Reporting Caveats

- Store s05 historical POS records cover 2026-08-01 through 2026-08-25 across 50 `pos_s05_z_reports`; 2026-08-26 remains open at 15:30:00.
- POS tender settlement totals ($26,414.70 across 2,077 tenders in `pos_s05_tenders`) exceed gross ticket amounts ($24,865.93) due to tips and non-ticket payment reconciliations.
- Flash extracts report 0 voids for Store 5, whereas network tables record 348 raw voids (`pos_voids_raw`) and 386 receipt voids (`receipt_voids`) across the full operational period.
- Operating hours and date bounds are partitioned strictly by `America/Los_Angeles` local time.