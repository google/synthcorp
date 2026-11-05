# Store s02 Shift Handover Note

Operational status and midday shift handover for store s02 as of 2026-08-21 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Shift Session | Active terminal session logged in `register_sessions` (378 chain-wide rows, window 2026-08-01 to 2026-08-21). |
| Drawer Audit | Cash reconciliation balancing `cash_drawer_counts` against `register_reconciliations` (378 rows each). |
| Raw POS Export | Store-level staging batch in `pos_s02_tickets` (2,537 tickets, $27,587.74 gross). |
| Midday Window | Trading interval between morning shift open (05:30) and midday handover (13:00) per `shift_templates`. |

## 2. Bespoke Metrics & Thresholds

- **Midday Ticket Average** = SUM(`pos_s02_tickets.amount`) / COUNT(`pos_s02_tickets.ticket_id`); baseline is $10.87 across 2,537 tickets.
- **Tender Realization Rate** = SUM(`pos_s02_tenders.amount`) / SUM(`pos_s02_tickets.amount`); evaluates $29,285.99 collected across 2,450 tenders vs. $27,587.74 ticket face value.
- **Modifier Attach Cost** = SUM(`receipt_line_modifiers.amount`) / COUNT(`receipt_line_modifiers.id`); targets $0.70 to $0.73 ($20,313.45 across 27,984 rows).
- **Drawer Discrepancy Flag** = `cash_drawer_counts.actual_amount` - `cash_drawer_counts.expected_amount`; chain-wide cash variance runs at -$0.08 average across 234 records in `int_cash_variances`.

## 3. Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Active loyalty member status for rewards | Yes |
| `ACTIVE` | Operational register terminal ready for transactions | Yes |
| `CLOSED` | Terminal reconciled via `pos_s02_z_reports` (60 reports) | No |
| `VOID` | Cancelled order line in `receipt_voids` (316 chain rows) | No |

## 4. Reporting Caveats

- Store s02 raw POS data spans 60 Z-reports (`pos_s02_z_reports`) through 2026-08-20; transactions on 2026-08-21 remain in active sessions before reconciliation.
- Staffing schedules follow America/Los_Angeles timezone; template coverage defines morning opening at 05:30 and handover at 13:00.
- Online orders through `dd_orders` (1,206) and `ue_orders` (1,122) dispatch via external partners and bypass cash drawer reconciliations.
- Item sales must reconcile against 6,284 lines in `pos_s02_ticket_items` ($28,466.75) rather than high-level receipt estimates.