# Store s07 Operational Checklist & Settlement Guide

Operational records for store `s07` across 2026-08-01 to 2026-08-13: 1,095 tickets ($11,360.57 gross revenue), 2,618 ticket items, 1,058 tenders ($12,148.52 tender total), and 26 Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register settlement record in `pos_s07_z_reports`; closes drawer sessions. |
| Grinder Calibration | Opening espresso dial-in logged in `grinder_calibrations`; valid readings range from 16.0 to 38.0. |
| Sanitation Check | Daily hygiene routine record from `sanitation_checks` (224 total entries across network). |
| Opening Window | Morning preparation period matching `shift_templates` starting at 05:30 (`America/Los_Angeles`). |

## 2. Settlement & Verification Formulas

- **Drawer Variance** = `actual_cash` − (`opening_float` + `cash_sales` − `paid_outs`), evaluated in `cash_drawer_counts` and `register_reconciliations`. Absolute variance > $0.00 requires supervisor escalation.
- **Tender Realization Rate** = SUM(`pos_s07_tenders.amount`) ÷ SUM(`pos_s07_tickets.gross_amount`); store `s07` realized $12,148.52 across 1,058 tenders over $11,360.57 ticket gross amount.
- **Ticket Item Density** = COUNT(`pos_s07_ticket_items.line_id`) ÷ COUNT(`pos_s07_tickets.ticket_id`); store `s07` benchmark is 2,618 lines ÷ 1,095 tickets = 2.39 items per ticket.

## 3. Settlement Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `CLOSED` | Register session finalized; 26 Z-reports posted for store `s07`. | Yes |
| `RECONCILED` | Drawer cash count matches tender totals in `register_reconciliations`. | Yes |
| `DISCREPANT` | Cash count deviates from recorded POS tenders in `cash_drawer_counts`. | Yes |
| `OPEN` | Active drawer session prior to end-of-day settlement. | No |

## 4. Reporting Caveats

- Workflow execution cannot be verified via `store_tasks` or `store_task_completions` (both 0 rows); audits must join `sanitation_checks` (224 rows), `temperature_readings` (896 rows), and `pos_s07_z_reports` (26 rows).
- Store `s07` operational dates strictly cover 2026-08-01 through 2026-08-13.
- Operating timestamps must evaluate against local timezone `America/Los_Angeles`.
- Chain register reconciliations match cash drawer counts exactly at 252 sessions across 18 registers.