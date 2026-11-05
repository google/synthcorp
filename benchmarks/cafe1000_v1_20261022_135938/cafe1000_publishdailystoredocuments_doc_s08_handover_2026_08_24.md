# Store s08 Shift Handover Reference

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active terminal operating window tracked in `register_sessions`. |
| Midday Handover | Shift transition logged at simulation timestamp 2026-08-24 15:30:00. |
| Z-Report | Final end-of-day register closure record in `pos_s08_z_reports` (46 rows logged). |
| Cash Reconciliation | Balance check between `cash_drawer_counts` and `register_reconciliations`. |

## Metrics & Thresholds

- **Store s08 Average Ticket** = SUM(`gross_amount`) / COUNT(`ticket_id`) from `pos_s08_tickets`; benchmark is $11.13 across 2,061 tickets ($22,948.59 gross revenue).
- **Store s08 Item Attachment Rate** = COUNT(`item_id`) from `pos_s08_ticket_items` ÷ COUNT(`ticket_id`) from `pos_s08_tickets`; benchmark is 2.54 items/ticket (5,225 items, $23,638.30 total item amount).
- **Store s08 Average Tender Amount** = SUM(`amount`) / COUNT(`tender_id`) from `pos_s08_tenders`; baseline is $12.29 across 1,989 transactions ($24,440.75 gross tender).
- **Drawer Balancing Variance** = `counted_amount` − `expected_amount` from `register_reconciliations`; tolerance threshold is exactly $0.00.

## Status Encodings

| Stored value | Meaning | Counts toward active coverage |
| --- | --- | --- |
| `OPEN` | Active register session accepting orders | Yes |
| `CLOSED` | Completed register session awaiting reconciliation | No |
| `RECONCILED` | Drawer counted and verified against system tenders | No |
| `Z_FINAL` | Session finalized with daily Z-report generated | No |

## Reporting Caveats

- `pos_s08_z_reports` span 2026-08-01 through 2026-08-23 (46 rows); transactions on 2026-08-24 15:30:00 remain intra-day and unposted to daily Z-summaries.
- Store s08 operates in `America/Los_Angeles`; all shift assignments and punch windows reflect local standard time.
- Labor coverage maps to `shift_templates` spanning 05:30 to 13:00; midday staffing shifts require active punches in `time_punches`.
- Tender records in `pos_s08_tenders` (1,989 records, $24,440.75) exceed ticket gross ($22,948.59) due to split payments and tip pooling.