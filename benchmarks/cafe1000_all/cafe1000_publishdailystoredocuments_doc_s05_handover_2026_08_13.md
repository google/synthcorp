# Store s05 Shift Handover Reference Note

Operational snapshot for store s05 as of 2026-08-13 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Cashier operational window in `register_sessions` tied to `cash_drawer_counts`. |
| Z-Report | Final end-of-shift register closure in `pos_s05_z_reports` (24 total records). |
| Midday Handover | Shift exchange between morning blocks (start 05:30) and afternoon relief. |
| Drawer Variance | Net difference between tenders and cash count in `register_reconciliations`. |

## 2. Metrics & Formulas

- **Average Ticket** = `SUM(total_amount)` ÷ `COUNT(ticket_id)` from `pos_s05_tickets`; ground truth is $10.24 ($10,243.56 across 1,000 tickets).
- **Items Per Ticket** = `COUNT(ticket_item_id)` ÷ `COUNT(ticket_id)` using `pos_s05_ticket_items`; evaluates to 2.37 (2,370 items across 1,000 tickets at $4.44 average).
- **Tender Ratio** = `SUM(tender_amount)` ÷ `SUM(total_amount)` comparing `pos_s05_tenders` ($10,850.41 across 967 rows) to `pos_s05_tickets`.
- **Cash Variance Allowance** = `SUM(variance_amount)` from `int_cash_variances`; benchmark network variance is -$0.12 per session (-$11.00 across 90 records).

## 3. Session Status Encodings

| Stored value | Meaning | Counts toward shift sales |
| --- | --- | --- |
| `OPEN` | Active register session during midday trading. | No (unsettled) |
| `CLOSED` | Shift ended; cash drawer pulled for handover. | Yes |
| `RECONCILED` | Reconciled against Z-report in `pos_s05_z_reports`. | Yes |
| `SUSPENDED` | Temporarily paused for statutory break (`sched_breaks`). | No |

## 4. Reporting Caveats

- `pos_s05_z_reports` spans 2026-08-01 to 2026-08-12; midday sessions on 2026-08-13 remain unposted until evening close.
- Staff coverage reflects 791 synchronized records across `shift_assignments`, `time_punches`, and `break_records` under 9 `shift_templates` (earliest 05:30, latest 13:00).
- `pos_s05_ticket_items` records base line prices; modifier surcharges are isolated in `pos_modifiers_raw`.
- Analytical cash variance tables (`int_cash_variances`) cover 2026-08-08 through 2026-08-12; earlier dates require direct queries against `register_reconciliations`.