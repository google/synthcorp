# Store s02 Shift Handover Reference

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS cashier drawer cycle logged in `register_sessions` (252 chain rows, 2026-08-01 to 2026-08-14). |
| Z-Report | Final end-of-day register closure record in `pos_s02_z_reports` (39 reports logged). |
| Midday Handover | Shift transition occurring at 13:00 per `shift_templates` (operating window 05:30 to 13:00). |
| Cash Variance | Discrepancy logged between physical drawer counts and system receipts in `int_cash_variances`. |

## Bespoke Metrics

- **Ticket Average** = SUM(`gross_amount`) / COUNT(`ticket_id`) from `pos_s02_tickets`; store s02 historical baseline is $10.06 across 1,635 tickets ($16,443.08 total).
- **Tender Average** = SUM(`amount`) / COUNT(`tender_id`) from `pos_s02_tenders`; store s02 baseline is $11.09 across 1,566 tenders ($17,370.09 total).
- **Basket Item Count** = COUNT(`item_id`) / COUNT(`ticket_id`) using `pos_s02_ticket_items` (3,800 items, $16,969.75 gross) against `pos_s02_tickets` (1,635 tickets).
- **Net Drawer Variance** = SUM(`variance_amount`) from `int_cash_variances`; network-wide run stands at -$16.00 across 108 reconciliation events (average -$0.15).

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Zero-value promotional or loyalty item release (`view_member_zrel_count_2026_08_14`) | No |

## Reporting Caveats

- Shift handover at simulation timestamp 2026-08-14 15:30:00 is midday active; `pos_s02_z_reports` contains 39 completed records spanning 2026-08-01 through 2026-08-13 only.
- Raw terminal polling queries must filter or account for 7 unmapped entries in `pos_sync_errors`.
- Shift staffing spans `05:30` opening to `13:00` handover, tracked strictly under `America/Los_Angeles` local store time.
- Midday compliance requires verifying `view_food_safety_log_summary_2026_08_14`, which contains 1 logged check for the date.