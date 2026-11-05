# Store s07 Shift Handover Operational Reference

Operational state as of 2026-08-13 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active cashier till interval tracked in `register_sessions` and `cash_drawer_counts`. |
| Z-Report | Final end-of-day register closing report compiled in `pos_s07_z_reports`. |
| Midday Handover | Shift transition window between morning (05:30) and afternoon shifts at 13:00. |
| Drawer Reconciliation | Balancing cash drawer counts against system tenders in `register_reconciliations`. |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Value** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s07_tickets` (Store s07 baseline: $10.23, 1,012 tickets, gross $10,354.34).
- **Item Attach Rate** = COUNT(`ticket_item_id`) ÷ COUNT(`ticket_id`) reading `pos_s07_ticket_items` (Store s07 baseline: 2.36 items/ticket across 2,391 items, gross $10,658.45 at $4.46 average).
- **Tender-to-Sales Ratio** = SUM(`tender_amount`) from `pos_s07_tenders` ÷ SUM(`total_amount`) from `pos_s07_tickets` (Store s07 baseline: 1.07 across 981 tenders totaling $11,082.59).
- **Shift Staffing Coverage** = COUNT(`actual_punch_id`) ÷ COUNT(`shift_assignment_id`) evaluating `time_punches` against `shift_assignments` (791 shift records system-wide).

## 3. Status Encodings

| Stored Value | Meaning | Counts in Session Totals |
| --- | --- | --- |
| `OPEN` | Unclosed register session in `register_sessions`. | No |
| `CLOSED` | Shift ended, cash count completed in `cash_drawer_counts`. | Yes |
| `RECONCILED` | Reconciled against tender totals in `register_reconciliations`. | Yes |
| `ZREL` | Validated release code for promotional or loyalty redemptions. | Yes |

## 4. Reporting Caveats

- `pos_s07_z_reports` contains 24 closed daily batches covering 2026-08-01 through 2026-08-12; reports for 2026-08-13 generate after evening close.
- Store s07 shifts follow `shift_templates` spanning 05:30 to 13:00; midday shift handover occurs at 13:00 before afternoon close.
- Gross tender amounts ($11,082.59) exceed ticket gross ($10,354.34) because `pos_s07_tenders` captures tip allocations and sales tax distributions.
- Register configurations across all 18 network registers rely exclusively on the `America/Los_Angeles` timezone.