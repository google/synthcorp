# Store s02 Shift Handover Reference Note

Operational snapshot at 2026-08-16 15:30:00 (America/Los_Angeles) across store s02 POS terminals and register sessions.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Shift transition occurring between morning template (05:30) and afternoon coverage (13:00–close). |
| Register Session | Terminal login tracking cash drawer counts and tender settlements (`register_sessions`). |
| Z-Report | End-of-day register closure record; 45 cumulative reports run for s02 through 2026-08-15 (`pos_s02_z_reports`). |
| Cash Variance | Discrepancy between closing count and system drawer balance (`int_cash_variances`). |

## 2. Shift Metrics & Thresholds

- **Average Ticket Value** = SUM(`total_amount`) ÷ COUNT(`ticket_id`). Store s02 baseline is $10.35 across 1,886 tickets totaling $19,525.36 gross revenue (`pos_s02_tickets`).
- **Item Attach Rate** = COUNT(`item_id`) ÷ COUNT(`ticket_id`). Benchmark is 2.38 items per ticket (4,488 items across 1,886 tickets, `pos_s02_ticket_items`).
- **Tender Realization** = SUM(`tender_amount`) ÷ SUM(`ticket_amount`). Store s02 cumulative tenders total $20,656.17 across 1,812 tender records (`pos_s02_tenders`).
- **Drawer Discrepancy Tolerance** = Absolute variance > $0.05 triggers audit review. Network cash variance averages -$0.04 across 144 records (`int_cash_variances`).

## 3. Register Status Encodings

| Stored value | Meaning | Counts toward reconciliation |
| --- | --- | --- |
| `OPEN` | Active register session accepting orders and punches. | No |
| `BALANCED` | Drawer counted matching expected cash within tolerance. | Yes |
| `VARIANCE` | Reconciled session with discrepancy logged to `int_cash_variances`. | Yes |
| `CLOSED` | Shift finalized, Z-report generated, drawer counted. | Yes |

## 4. Reporting Caveats

- Store s02 cumulative totals (1,886 tickets, 4,488 ticket items, 1,812 tenders) cover through 2026-08-15; active 2026-08-16 midday sessions remain in open status until evening Z-report batching.
- Shift assignments and time clock punches maintain 1:1 synchronization across 975 scheduled punches (`time_punches`) and 975 break logs (`break_records`).
- Daily food safety and sanitation logs require at least 1 verified inspection record per shift; 2026-08-16 logged 1 check as of 15:30:00 (`view_food_safety_log_summary_2026_08_16`).