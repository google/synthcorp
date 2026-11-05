# Store s01 Shift Handover Note

Operational status through 2026-08-15 15:30:00 for Store s01 across register sessions, midday staffing coverage, and drawer reconciliations.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active cashier operating period in `register_sessions`, balanced via `cash_drawer_counts`. |
| Tender Reconciliation | Variance check comparing counted cash against `pos_s01_tenders` and terminal totals. |
| Z-Report | Final end-of-day register closure record in `pos_s01_z_reports` (42 cumulative rows through 2026-08-14). |
| Midday Handover | Operational shift interval between template shifts `05:30` (open) and `13:00` (midday swing). |

## 2. Key Metrics & Formulas

- **Store s01 Average Ticket**: `SUM(pos_s01_tickets.amount) / COUNT(pos_s01_tickets.id)` = $10.44 ($18,738.74 gross across 1,795 tickets).
- **Item Average Line Yield**: `SUM(pos_s01_ticket_items.amount) / COUNT(pos_s01_ticket_items.id)` = $4.48 ($19,295.10 across 4,311 items).
- **Tender Realization**: `SUM(pos_s01_tenders.amount) / COUNT(pos_s01_tenders.id)` = $11.49 ($20,033.52 across 1,743 payments).
- **Cash Drawer Imbalance**: Counted drawer cash minus expected system tender total (`int_cash_variances` tracks -$15.00 net variance across 126 network-wide audits).

## 3. Register & System Encodings

| Stored Code / Value | Functional Meaning | Counts Toward Shift Sales |
| --- | --- | --- |
| `05:30` | Early morning open shift start (`shift_templates`). | Yes |
| `13:00` | Midday handover / swing shift start (`shift_templates`). | Yes |
| `America/Los_Angeles` | Store timezone operational boundary (`dim_store`, `sched_locations`). | Yes |
| `Z-Report` | Closed register daily summary balance (`pos_s01_z_reports`). | No (Reporting summary) |

## 4. Reporting Caveats

- Store s01 raw tickets (`pos_s01_tickets`: 1,795 rows, $18,738.74) exclude direct delivery dispatches handled outside POS registers.
- POS Z-reports run through 2026-08-14 (42 store reports); midday 2026-08-15 registers remain open in active session state until evening close.
- 7 global terminal sync anomalies (`pos_sync_errors`) occurred across network devices; reconcile register items (`pos_s01_ticket_items`) directly against drawer counts.