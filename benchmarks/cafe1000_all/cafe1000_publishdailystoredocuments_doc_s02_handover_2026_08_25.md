# Store s02 Shift Handover Reference Note

Store s02 operational handover baseline as of 2026-08-25 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Operational transition window covering shift templates starting between 05:30 and 13:00. |
| Register Session | Discrete terminal assignment tracked in `register_sessions` (456 network rows, 2026-08-01 to 2026-08-25). |
| Drawer Reconciliation | Matching of `cash_drawer_counts` against register expected totals in `register_reconciliations` (450 rows). |
| Z-Report Run | End-of-session register closeout report; Store s02 logged 72 reports across 2026-08-01 to 2026-08-24. |

## 2. Bespoke Metrics & Operational Thresholds

- **Average Register Ticket** = SUM(`pos_s02_tickets.total_amount`) ÷ COUNT(`pos_s02_tickets.ticket_id`). Store s02 baseline is $11.32 across 3,071 tickets ($34,754.69 total).
- **Tender Realization Rate** = SUM(`pos_s02_tenders.amount`) ÷ SUM(`pos_s02_tickets.total_amount`). Stored tender volume is 2,965 rows totalling $36,906.78 ($12.45 average tender).
- **Item Basket Depth** = COUNT(`pos_s02_ticket_items.item_id`) ÷ COUNT(`pos_s02_tickets.ticket_id`). Store s02 ratio is 2.57 items/ticket (7,900 items, $35,880.75 gross).
- **Cash Variance Breach** = ABS(`cash_drawer_counts.actual_amount` - `cash_drawer_counts.expected_amount`). Variance > $0.00 requires immediate reconciliation; network net cash variance logged across 306 records is -$29.00.

## 3. Register Session & Shift Encodings

| Stored Code | Status Meaning | Counts Toward Shift Labor |
| --- | --- | --- |
| `OPEN` | Active register session accepting orders | Yes |
| `RECONCILED` | Terminal drawer counted and matched via `register_reconciliations` | Yes |
| `DISCREPANT` | Drawer variance non-zero requiring management sign-off | Yes |
| `CLOSED` | Finalized session with terminal Z-report generated | No |

## 4. Reporting Caveats

- Midday handover logs at 15:30:00 capture unfinalized daily sessions; table `pos_s02_z_reports` reflects completed data only through 2026-08-24.
- Labor alignment requires pairing `shift_assignments` (1,527 rows) with `time_punches` (1,527 rows) and `break_records` (1,527 rows); unpunched breaks distort shift coverage hours.
- Food safety sanitation and chill checks require validation in `temperature_readings` (1,601 rows) and `sanitation_checks` (400 rows) before drawer handover.