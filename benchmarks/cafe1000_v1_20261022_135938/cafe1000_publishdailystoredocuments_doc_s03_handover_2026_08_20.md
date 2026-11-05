# Store s03 Shift Handover Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Operational span between drawer assignment and close in `register_sessions`. |
| Midday Handover | Shift transition occurring at `13:00`, relieving the morning shift starting at `05:30`. |
| Z-Report | Final end-of-session financial balancing batch stored in `pos_s03_z_reports`. |
| Cash Drawer Count | Cash audit record stored in `cash_drawer_counts` evaluated during shift swap. |

## Metrics and Thresholds

- **Average Ticket Value** = `pos_s03_tickets.amount` ÷ record count. Baseline is $10.74 ($16,597.08 across 1,545 tickets).
- **Average Item Price** = `pos_s03_ticket_items.amount` ÷ item count. Baseline is $4.49 ($17,087.75 across 3,802 items).
- **Average Tender Settlement** = `pos_s03_tenders.amount` ÷ tender count. Baseline is $11.84 ($17,647.81 across 1,491 tenders).
- **Drawer Discrepancy** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`. Variance threshold is $0.00; balances populate `register_reconciliations`.

## Shift and Terminal Encodings

| Stored value | Meaning | Counts toward shift activity |
| --- | --- | --- |
| `05:30` | Morning opening shift template start in `shift_templates` | Yes |
| `13:00` | Midday handover shift template start in `shift_templates` | Yes |
| `America/Los_Angeles` | Store operational timezone across `stores` and `dim_store` | Yes |

## Reporting Caveats

- Database state is cut at 2026-08-20 15:30:00; `pos_s03_z_reports` contains 38 completed Z-reports spanning 2026-08-01 to 2026-08-19. Midday 2026-08-20 reconciliations are in-progress.
- Total `pos_s03_tickets` (1,545 records) and `pos_s03_tenders` (1,491 records) diverge due to split tenders and combined drawer payments.
- Network-wide register totals reflect 18 `registers`, 18 `pos_terminal_configs`, 360 `register_sessions`, 360 `cash_drawer_counts`, and 360 `register_reconciliations`.
- Labor reporting for handover coverage joins `shift_assignments` (1,233 rows) to `time_punches` (1,233 rows) against the 6 standard `job_roles`.