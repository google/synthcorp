# Store s03 Shift Handover Note

Midday operational handover reference for store s03 covering register sessions, staffing coverage, and midday drawer balances as of 2026-08-26 15:30:00 (America/Los_Angeles).

## Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Mid-shift register count and staff transition between morning (open–11:00) and afternoon (14:00–close) coverage. |
| Register Session | Active POS drawer assignment tracked in `register_sessions` (474 rows system-wide, 2026-08-01 to 2026-08-26). |
| Cash Variance | Net difference between physical drawer count in `cash_drawer_counts` and system expected tender in `register_reconciliations`. |
| Z-Report | Final end-of-day register closure record in `pos_s03_z_reports` (50 store rows, 2026-08-01 to 2026-08-25). |

## Bespoke Metric Formulas and Thresholds

- **Store s03 Average Ticket**: SUM(`pos_s03_tickets.amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Handover baseline is $11.54 across 2,039 tickets ($23,538.49 gross revenue).
- **Tender Penetration**: COUNT(`pos_s03_tenders.tender_id`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Recorded at 1,965 tenders totaling $24,958.11 (average ticket $12.70).
- **Items Per Ticket**: COUNT(`pos_s03_ticket_items.item_id`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Store s03 baseline is 2.62 items (5,343 items totaling $24,229.35 at $4.53 average).
- **Drawer Discrepancy Flag**: Threshold triggers if ABS(`cash_drawer_counts.actual_amount` - `cash_drawer_counts.expected_amount`) > $0.00. Network variance across `int_cash_variances` sits at -$38.00 across 324 records.

## Register Status and Session Encodings

| Stored value | Meaning | Counts toward active coverage |
| --- | --- | --- |
| `OPEN` | Active register session accepting sales; drawer in counter use. | Yes |
| `RECONCILED` | Handover count verified via `cash_drawer_counts` and balanced. | Yes |
| `CLOSED` | Shift ended, Z-report generated in `pos_z_reports`. | No |
| `SUSPENDED` | Temporary offline status; triggers POS sync verification. | No |

## Reporting Caveats

- Z-reports (`pos_s03_z_reports`) cover historical completed days up to 2026-08-25; intra-day transactions for 2026-08-26 remain in active open sessions until evening close.
- Store staffing hours derive from `shift_templates` (earliest 05:30, latest 13:00) joined against 1,577 `time_punches` and `break_records`.
- Food safety sanitation logs must verify zero infractions; `view_food_safety_log_summary_2026_08_26` records 0 flags.
- Offline device sync discrepancies must be checked against `pos_sync_errors` (11 rows across network).