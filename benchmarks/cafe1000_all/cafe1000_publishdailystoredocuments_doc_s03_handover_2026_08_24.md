# Store s03 Shift Handover Operational Reference

Operational state as of 2026-08-24 15:30:00 (America/Los_Angeles). Store s03 POS baseline reflects 1,887 tickets ($21,362.44 gross, $11.32 average ticket), 4,858 ticket items ($21,972.55 gross), 1,816 tenders ($22,631.20 gross), and 46 Z-reports through 2026-08-23.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Single operational window logged in `register_sessions` between drawer open and drawer close. |
| Drawer Reconciliation | Audit record in `register_reconciliations` matching system sales against `cash_drawer_counts`. |
| Midday Handover | Transition between morning (templates from 05:30) and afternoon shifts at 13:00. |
| Z-Report | Final register daily reading stored in `pos_s03_z_reports` (46 historical runs). |

## 2. Bespoke Metric Formulas and Thresholds

- **Cash Drawer Variance** = `actual_amount` − `expected_amount` from `cash_drawer_counts` and `register_reconciliations`; network baseline variance ran at -$0.13 average across 288 records in `int_cash_variances`.
- **Shift Ticket Average** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s03_tickets`; operational benchmark is $11.32.
- **Item Attach Rate** = COUNT(`item_id`) from `pos_s03_ticket_items` ÷ COUNT(`ticket_id`) from `pos_s03_tickets`; store s03 standard is 2.57 items/ticket (4,858 ÷ 1,887).
- **Labor Punch Adherence** = COUNT(`time_punches`) ÷ COUNT(`shift_assignments`); target is 1.0 (network-wide parity at 1,476 punches to 1,476 scheduled assignments).

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Shift Handover |
| --- | --- | --- |
| `OPEN` | Active register session accumulating line items and tenders. | Yes |
| `CLOSED` | Shift ended; drawer count submitted in `cash_drawer_counts`. | Yes |
| `RECONCILED` | Balanced drawer count certified against POS terminal total. | Yes |
| `SUSPENDED` | Session halted pending midday supervisor override. | No |

## 4. Reporting Caveats

- `pos_s03_z_reports` contains 46 rows terminating on 2026-08-23; intra-day transactions for 2026-08-24 exist only in open `register_sessions` until end-of-day audit.
- Tender gross ($22,631.20) exceeds ticket gross ($21,362.44) due to tips processed through 1,816 tenders versus 1,887 tickets.
- Shift assignments adhere to `shift_templates` spanning 05:30 to 13:00 under timezone `America/Los_Angeles`.
- Midday metrics prior to 15:30:00 must query live POS staging tables; summaries in `daily_sales_summary` update post-close.