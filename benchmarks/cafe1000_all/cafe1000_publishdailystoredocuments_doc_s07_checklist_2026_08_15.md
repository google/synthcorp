# Store s07 Opening and Closing Checklist Reference

Operational window 2026-08-01 to 2026-08-14 for store s07 covers 1,189 tickets ($12,480.40), 1,148 tenders ($13,304.42), and 28 register Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register settlement and balancing record in `pos_s07_z_reports`. |
| Drawer Count | Physical cash audit record stored in `cash_drawer_counts`. |
| Sanitation Check | Routine cleanliness and food safety inspection record in `sanitation_checks`. |
| Shift Opening | Earliest store shift configuration beginning at 05:30 in `shift_templates`. |

## 2. Bespoke Metric Formulas and Thresholds

- **Cash Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`. Variance threshold is $0.00; tracked in `int_cash_variances` (126 rows net $-15.00).
- **Average Ticket Amount** = SUM(`pos_s07_tickets.gross_amount`) ÷ COUNT(`pos_s07_tickets.id`). Baseline threshold is $10.50 (actual: $12,480.40 ÷ 1,189 tickets = $10.50).
- **Average Item Price** = SUM(`pos_s07_ticket_items.amount`) ÷ COUNT(`pos_s07_ticket_items.id`). Operational value is $4.48 (2,868 items totaling $12,856.75).
- **Settlement Cadence** = COUNT(`pos_s07_z_reports.id`) ÷ operational days. Benchmark is exactly 2 Z-reports per day (28 records across 14 operational days).

## 3. Status Encodings

| Stored value | Meaning | Settled / Valid |
| --- | --- | --- |
| `ZREL` | Verified register release and settlement report | Yes |
| `ACTIVE_L2` | Cleared sanitation routine and temperature check | Yes |
| `PENDING` | Shift closing audit or reconciliation in progress | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist verification relies directly on `sanitation_checks` (240 network rows) and `register_reconciliations` (270 network rows).
- `pos_s07_z_reports` strictly spans 2026-08-01 through 2026-08-14; closing data for 2026-08-15 is unpopulated due to the 15:30:00 simulation cutoff.
- Tender settlement in `pos_s07_tenders` ($13,304.42 across 1,148 records) exceeds ticket totals ($12,480.40 across 1,189 tickets) due to tips and tender adjustments.
- Shift assignments operate against 9 `shift_templates`, ranging from earliest open at 05:30 to close at 13:00.