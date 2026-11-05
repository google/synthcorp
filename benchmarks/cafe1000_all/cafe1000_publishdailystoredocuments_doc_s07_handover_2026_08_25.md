# Store s07 Shift Handover Reference Note

Operational snapshot as of 2026-08-25 15:30:00 for Store s07 (`America/Los_Angeles`). Cumulative POS totals reflect 2,023 tickets, 5,184 items, and 48 historical Z-reports through 2026-08-24.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Shift transition occurring at 15:30:00 between morning templates (05:30 start) and evening coverage. |
| Register Session | Active POS terminal drawer cycle tracked in `register_sessions` (456 system-wide rows). |
| Cash Reconciliation | Physical-to-expected drawer verification recorded in `register_reconciliations` (450 balanced runs). |
| Z-Report | Final end-of-day register closure report stored in `pos_s07_z_reports` (48 records for s07). |

## 2. Metric Formulas and Thresholds

- **Average Ticket Amount** = SUM(`pos_s07_tickets.amount`) ÷ COUNT(`pos_s07_tickets.ticket_id`). Store baseline is $11.33 ($22,920.71 across 2,023 tickets).
- **Item Attach Rate** = COUNT(`pos_s07_ticket_items.line_id`) ÷ COUNT(`pos_s07_tickets.ticket_id`). Store target is ≥ 2.50; s07 runs at 2.56 (5,184 items, $23,568.30 gross).
- **Tender Realization Rate** = SUM(`pos_s07_tenders.amount`) ÷ SUM(`pos_s07_tickets.amount`). Store s07 benchmark is 1.063 ($24,362.55 across 1,949 tenders).
- **Staffing Punch Ratio** = COUNT(`time_punches`) ÷ COUNT(`shift_assignments`). Must equal exactly 1.00 (1,527 punches matched to 1,527 assignments).

## 3. Session and Register Status Encodings

| Stored Value | Meaning | Counts Toward Reconciled Revenue |
| --- | --- | --- |
| `OPEN` | Active midday session; drawer actively accepting transactions. | No |
| `PENDING_RECON` | Terminal session ended; awaiting physical count submission. | No |
| `RECONCILED` | Reconciled against `cash_drawer_counts`; variance archived. | Yes |
| `AUDIT_HOLD` | Drawer discrepancy requiring store manager sign-off. | No |

## 4. Reporting Caveats

- Operating window for `pos_s07_z_reports` spans 2026-08-01 to 2026-08-24; the 2026-08-25 trading day remains unclosed.
- Network-wide, 450 drawer counts match 450 reconciliations; 6 open register sessions system-wide remain active as of 15:30:00.
- POS tender volume ($24,362.55) exceeds ticket revenue ($22,920.71) due to tips pooled at tender capture.
- Shift assignments span templates from 05:30 to 13:00; time clock records map 1:1 without unpunched assignments.