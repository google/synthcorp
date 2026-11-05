# Store s04 Shift Handover Reference

Operational state for Store s04 through 2026-08-26 15:30:00 America/Los_Angeles across registers, sessions, and labor coverage.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS login window tracked in `register_sessions`. |
| Z-Report | Final daily register closure record stored in `pos_s04_z_reports`. |
| Drawer Count | Cash audit recorded in `cash_drawer_counts` prior to reconciliation. |
| Midday Handover | Shift exchange transitioning from morning (05:30) to afternoon (13:00) coverage. |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Amount** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s04_tickets`; store baseline is $11.47 across 2,086 tickets ($23,932.33 total).
- **Items Per Ticket** = COUNT(`item_id`) from `pos_s04_ticket_items` ÷ COUNT(`ticket_id`) from `pos_s04_tickets`; baseline is 2.61 items/ticket (5,438 total items).
- **Tender Realization** = SUM(`amount`) in `pos_s04_tenders` ($25,311.23 across 1,997 transactions; average $12.67) evaluated against ticket gross.
- **Drawer Variance** = `actual_amount` − `expected_amount` from `int_cash_variances`; network net is -$38.00 across 324 entries with an audit trigger at ±$5.00.

## 3. Register & Shift Status Encodings

| Stored value | Meaning | Included in reconciled sales |
| --- | --- | --- |
| `OPEN` | Session active on register; drawer in use. | No |
| `CLOSED` | Session ended; awaiting physical cash count. | No |
| `RECONCILED` | Balanced against `cash_drawer_counts` and `pos_s04_z_reports`. | Yes |
| `ZREL` | Reconciled shift register batch released to accounting. | Yes |

## 4. Reporting Caveats

- Store s04 has 50 Z-reports logged through 2026-08-25; August 26 midday sessions remain unreconciled as of 15:30:00.
- POS tender count (1,997) differs from ticket volume (2,086) due to split payments and non-tendered promotional redemptions.
- Across all 24 registers, 474 register sessions exist against 468 drawer counts and reconciliations, leaving 6 active midday sessions open.
- Staff coverage templates run from 05:30 to 13:00; midday relief hours must be reconciled against the 1,577 systemwide `time_punches` and `shift_assignments`.