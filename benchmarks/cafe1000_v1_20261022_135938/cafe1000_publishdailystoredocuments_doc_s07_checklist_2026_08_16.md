# Store s07 Opening and Closing Checklist Reference

Operational reference for Store s07 covering opening procedures, register settlement reconciliation, and sanitation verification between 2026-08-01 and 2026-08-15.

## Terminology

| Term | Definition |
| --- | --- |
| `pos_s07_z_reports` | Daily closing register settlement audit; 30 records logged across the 15-day reporting period. |
| `register_reconciliations` | Formal register balance verifying physical drawer count against tenders (288 system records). |
| `sanitation_checks` | Food contact surface, line hygiene, and operational sanitation logs (256 system records). |
| `grinder_calibrations` | Opening equipment check logging espresso grinder dial-in within operational limits. |

## Bespoke Metrics & Operational Thresholds

- **Register Settlement Variance** = `pos_s07_tenders.amount` - `pos_s07_z_reports.gross_amount`. Cumulative s07 tenders across 1,196 records equal $13,808.73 against 1,241 tickets ($12,992.95 gross).
- **Average Ticket Benchmark** = SUM(`pos_s07_tickets.amount`) ÷ COUNT(`pos_s07_tickets.ticket_id`). Store s07 target baseline is $10.47.
- **Item Sales Unit Average** = SUM(`pos_s07_ticket_items.amount`) ÷ COUNT(`pos_s07_ticket_items.item_id`). Store s07 baseline is $4.49 across 2,980 items ($13,387.50 gross).
- **Grinder Calibration Threshold** = `grinder_calibrations.setting_value`. Operational dial-in range must register between 16.0 and 38.0.
- **Cash Variance Network Threshold** = SUM(`int_cash_variances.variance_amount`). Systemwide variance totaled $-6.00 across 144 records (mean of $-0.04 per reconciliation).

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task auditing relies directly on `pos_s07_z_reports` (30 rows) and `register_reconciliations` (288 rows).
- Opening checklist procedures align with shift templates starting at 05:30, with closing handovers configured at 13:00 in `America/Los_Angeles`.
- The current simulation timestamp is 2026-08-16 15:30:00; checklist and register records for 2026-08-16 remain unclosed in `pos_s07_z_reports`.
- Daily food safety verification relies on 256 `sanitation_checks` and 1,024 `temperature_readings` recorded across store equipment.