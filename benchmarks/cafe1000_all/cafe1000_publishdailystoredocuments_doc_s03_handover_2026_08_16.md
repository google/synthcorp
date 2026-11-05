# Store s03 Shift Handover Note

Operational summary and handover state for Store s03 covering 2026-08-01 through 2026-08-16 (simulation timestamp 2026-08-16 15:30:00).

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active cashier shift period logged in `register_sessions` (288 company-wide sessions, 2026-08-01 to 2026-08-16). |
| Z-Report | End-of-day register closing report stored in `pos_z_reports` / `pos_s03_z_reports` (30 records for s03). |
| Midday Handover | Operational transfer occurring between morning and afternoon shifts, reconciling drawer cash and labor coverage. |
| Drawer Count | Physical cash audit recorded in `cash_drawer_counts` paired with `register_reconciliations`. |

## Key Metrics & Formulas

- **Store s03 POS Gross Revenue** = SUM(`pos_s03_tickets.amount`) = $12,750.85 across 1,206 tickets (average ticket $10.57).
- **Store s03 Tender Total** = SUM(`pos_s03_tenders.amount`) = $13,550.93 across 1,160 tender records (average tender $11.68).
- **Store s03 Item Sales** = SUM(`pos_s03_ticket_items.amount`) = $13,142.75 across 2,940 ticket item rows (average $4.47).
- **Cash Variance** = `cash_drawer_counts.actual_amount` - `cash_drawer_counts.expected_amount` (tracked in `int_cash_variances`; network variance sum $-6.00 across 144 audits).

## Register & Handover Encodings

| Stored value | Meaning | Included in Revenue |
| --- | --- | --- |
| `pos_s03_tickets` | Completed POS sales tickets (1,206 records) | Yes |
| `receipt_voids` | Line or ticket cancellations (240 records network-wide) | No |
| `refunds` | Processed transaction refunds (32 network records, $168.00 total) | No |
| `pos_s03_z_reports` | Reconciled register closures (30 reports, 2026-08-01 to 2026-08-15) | Yes |

## Reporting Caveats

- Store s03 Z-reports cover 2026-08-01 through 2026-08-15 (30 reports); midday handover data for 2026-08-16 is open until night closure.
- Labor shifts adhere to `shift_templates` spanning 05:30 to 13:00; midday relief coverage pulls from scheduled time clock entries (`sched_time_clock` 905 total records).
- All store timestamps operate strictly in `America/Los_Angeles`.
- Total tender amounts exceed ticket subtotals due to included taxes, modifiers ($0.73 average modifier on `receipt_line_modifiers`), and tips logged under `tip_pools`.