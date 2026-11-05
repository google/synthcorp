# Store s05 Opening and Closing Checklist Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Opening procedures executed before 05:30 covering station readiness and dial-in. |
| Z-Report | Final end-of-day register reading from `pos_s05_z_reports` used to verify settlement totals. |
| Register Settlement | Daily closing drawer balance verified against `register_reconciliations` and `pos_s05_tenders`. |
| Sanitation Routine | Periodic line and station cleanings recorded under `sanitation_checks`. |

## 2. Bespoke Metrics

- **Average Ticket (s05)** = SUM(`pos_s05_tickets.amount`) ÷ COUNT(`pos_s05_tickets.ticket_id`); baseline is $10.31 across 1,077 tickets ($11,107.79 total).
- **Register Tender Capture** = SUM(`pos_s05_tenders.amount`); benchmarks at $11,744.56 across 1,040 tender records.
- **Drawer Reconciliation Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`; tracked against network net variance of -$16.00 across 108 rows in `int_cash_variances`.
- **Sanitation Check Frequency** = COUNT(`sanitation_checks.check_id`); 224 logs completed system-wide between 2026-08-01 and 2026-08-14 (16 runs/day network target).

## 3. Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `CLOSED` | Shift ended, drawer counted, and Z-report generated. | Yes |
| `OPEN` | Active register session following opening checklist. | No |
| `VARIANCE` | Cash drawer discrepancy flagged during reconciliation. | Yes |
| `PASS` | Sanitation inspection or temperature check cleared. | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` have 0 rows; task validation must query proxy operational logs (`sanitation_checks`, `pos_s05_z_reports`) against the 12 `store_task_templates`.
- Store s05 settlement history spans 2026-08-01 to 2026-08-13 across 26 Z-reports (2 per operational day).
- All opening shifts run on America/Los_Angeles local time with shift template start at 05:30.
- Net sales in `pos_s05_tickets` ($11,107.79) do not match `pos_s05_tenders` ($11,744.56) due to tip additions and over/short drawer balancing.