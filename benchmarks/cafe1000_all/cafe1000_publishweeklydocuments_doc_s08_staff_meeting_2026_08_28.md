# Store s08 Staff Meeting Minutes - Week Ending 2026-08-28 18:00:00

Store s08 operational review covering barista shift allocations, register reconciliations, and customer survey ratings for the cycle ending 2026-08-28 17:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Barista Shift | Record in `shift_assignments` tied to Barista in `dim_job_role` for store s08. |
| Z-Report Session | Closed register balance entry recorded in `pos_s08_z_reports` (54 entries total). |
| Drawer Variance | Difference between physical count and logged tender in `cash_drawer_counts`. |
| Survey Response | Feedback record in `survey_responses` linked to store visits via `customer_surveys`. |

## 2. Bespoke Metrics

- **Average Ticket (s08)** = SUM(`pos_s08_tickets.total_amount`) ÷ COUNT(`pos_s08_tickets.ticket_id`). Realized average is $11.42 across 2,356 tickets ($26,916.60 gross).
- **Item Attach Rate** = COUNT(`pos_s08_ticket_items.item_id`) ÷ COUNT(`pos_s08_tickets.ticket_id`). Target is ≥ 2.50; s08 achieved 2.60 (6,117 items ÷ 2,356 tickets).
- **Tender Realization Rate** = SUM(`pos_s08_tenders.amount`) ÷ SUM(`pos_s08_tickets.total_amount`). Evaluates over/under-collection; s08 posted $28,695.27 across 2,276 tenders.
- **Reconciliation Discrepancy** = `cash_drawer_counts.counted_amount` − `register_reconciliations.expected_amount`. Threshold is ±$0.00; aggregate variance averaged -$0.09.

## 3. Status Encodings

| Stored value | Meaning | Counts toward labor / sales |
| --- | --- | --- |
| `ACTIVE_L2` | Active Tier 2 loyalty patron response | Yes (weights survey score) |
| `ZREL` | Zero-revenue loyalty or reward receipt | Yes (counts for traffic, not gross sales) |
| `CLOSED` | Balanced session in `pos_s08_z_reports` | Yes (finalizes register audit) |
| `FLAGGED` | Drawer variance exceeding tolerance | No (held for manager sign-off) |

## 4. Reporting Caveats

- `pos_s08_tickets` (2,356 rows) and `pos_s08_z_reports` (54 rows) reflect transactions from 2026-08-01 through 2026-08-27; 2026-08-28 intraday receipts are unbatched.
- Barista scheduling follows 9 shift templates (`shift_templates`) between 05:30 and 13:00; punches exceeding schedules map to `stg_sched_time_clock`.
- Chain customer feedback contains 192 rows in `survey_responses` across 32 `customer_surveys`; ratings lacking a verified transaction ID are excluded.
- Third-party app adjustments (94 in `dd_adjustments`, 99 in `ue_disputes`) post externally and do not balance inside register drawer reconciliations.