# Store s04 Opening and Closing Checklist Reference

Operational checklist covering opening procedures, register settlement verification, and sanitation routines for store s04 as of 2026-08-22 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final daily register settlement reading recorded in `pos_s04_z_reports` (42 records, 2026-08-01 to 2026-08-21). |
| Cash Drawer Count | Physical count entry in `cash_drawer_counts` executed at opening baseline and shift close. |
| Register Reconciliation | Session balance pairing counted cash against register expected totals in `register_reconciliations`. |
| Sanitation Check | Food safety and cleaning inspection logged in `sanitation_checks` across opening and closing routines. |

## 2. Metric Formulas and Operational Thresholds

- **Cash Drawer Variance** = `counted_amount` − `expected_amount` read from `register_reconciliations`. System net variance totals $-18.00 across 252 entries in `int_cash_variances`.
- **Register Tender Settlement** = SUM(`amount`) grouped by `tender_type` from `pos_s04_tenders`. Store s04 logged 1,683 tenders totaling $20,511.93 (average $12.19).
- **Average Ticket Value** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s04_tickets`. Store s04 ticket average is $11.04 across 1,758 tickets ($19,412.15 gross).
- **Line Item Distribution** = SUM(`extended_amount`) ÷ COUNT(`item_id`) from `pos_s04_ticket_items`. Store s04 baseline is $4.51 across 4,434 line items ($19,999.10 gross).

## 3. Reconciliation Status Encodings

| Stored value | Meaning | Counts toward closed settlement |
| --- | --- | --- |
| `BALANCED` | Drawer cash matches expected register total exactly. | Yes |
| `OVER_SHORT` | Discrepancy logged; net variance writes to `int_cash_variances`. | Yes |
| `PENDING_CLOSE` | Open register session without finalized drawer count. | No |
| `RECONCILED` | Register settlement verified against `pos_s04_z_reports`. | Yes |

## 4. Reporting Caveats

- `pos_s04_z_reports` contains 42 records from 2026-08-01 through 2026-08-21, reflecting exactly two Z-reports per calendar day across active registers.
- Live register sessions (`register_sessions`, 402 rows) and drawer counts (`cash_drawer_counts`, 396 rows) extend through 2026-08-22, whereas POS store exports cut off on 2026-08-21.
- Opening shifts align to shift templates starting at 05:30 America/Los_Angeles.
- Sanitation checklists must be queried directly from `sanitation_checks` (352 rows); `ops_mart_task_compliance` contains 0 rows.