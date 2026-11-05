# Store s06 Shift Handover Reference

## Terminology

| Term | Definition |
| --- | --- |
| Handover Session | Active `register_sessions` record closed at the midday shift transition. |
| Z-Report | Balancing record in `pos_s06_z_reports` generated per register after closure. |
| Midday Cut | Morning-to-afternoon handover boundary matching `shift_templates` (05:30 to 13:00). |
| Cash Variance | Drawer difference logged in `int_cash_variances` between drawer count and tenders. |

## Bespoke Metric Formulas

- **Average Ticket** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s06_tickets`; store benchmark is $9.65 across 728 tickets ($7,022.96 gross volume).
- **Average Item Amount** = SUM(`item_amount`) ÷ COUNT(`item_id`) from `pos_s06_ticket_items`; baseline is $4.40 across 1,648 lines ($7,248.45 gross volume).
- **Average Tender Amount** = SUM(`amount`) ÷ COUNT(`tender_id`) from `pos_s06_tenders`; baseline is $10.60 across 702 tenders ($7,438.85 gross volume).
- **Drawer Discrepancy** = `counted_amount` − `expected_amount` from `register_reconciliations`; threshold breach triggers if below network baseline -$0.08 from `int_cash_variances`.

## Status Encodings

| Stored value | Meaning | Counts in Audited Sales |
| --- | --- | --- |
| `OPEN` | Active register session accepting live orders. | Yes |
| `RECONCILED` | Closed session matched against `cash_drawer_counts` (180 total records). | Yes |
| `SUSPENDED` | Paused terminal session during shift changeover. | No |
| `ZREL` | Reconciled session batch released per `view_member_zrel_count_2026_08_10`. | Yes |

## Reporting Caveats

- Operating window reflects `America/Los_Angeles`; simulation timestamp 2026-08-10 15:30:00 falls in the afternoon shift following the 13:00 midday cut.
- `pos_s06_z_reports` contains 18 historical records spanning 2026-08-01 through 2026-08-09; reports for 2026-08-10 compile at end-of-day.
- Midday operational compliance on 2026-08-10 confirms 4 completed checks in `view_food_safety_log_summary_2026_08_10`.
- System cash variances across 36 records in `int_cash_variances` net to $-3.00 (average $-0.08 per drawer).