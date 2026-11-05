# Store s05 Shift Handover Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS operational period in `register_sessions` spanning open to close. |
| Z-Report | Final end-of-shift register reconciliation balancing tenders in `pos_s05_z_reports`. |
| Midday Handover | Shift changeover point occurring between morning open (05:30) and afternoon shift (13:00). |
| Cash Variance | Discrepancy between counted drawer cash and logged tenders in `int_cash_variances`. |

## Metric Formulas and Operational Thresholds

- **Average Ticket Value** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s05_tickets`; store s05 historical baseline is $11.25 across 1,885 tickets ($21,205.78 gross).
- **Items Per Ticket** = COUNT(`item_id`) from `pos_s05_ticket_items` ÷ COUNT(`ticket_id`) from `pos_s05_tickets`; store s05 baseline is 2.55 items (4,804 items ÷ 1,885 tickets).
- **Average Tender Amount** = SUM(`amount`) ÷ COUNT(`tender_id`) from `pos_s05_tenders`; store s05 baseline is $12.34 across 1,826 tenders ($22,534.82 total).
- **Cash Discrepancy Limit** = Actual count in `cash_drawer_counts` minus system expected in `register_reconciliations`; acceptable variance tolerance is $0.00.

## Status Encodings

| Stored value | Meaning | Counts toward shift sales |
| --- | --- | --- |
| `OPEN` | Active register session currently processing sales. | Yes |
| `CLOSED` | Concluded register session awaiting manager reconciliation. | Yes |
| `RECONCILED` | Register session balanced against drawer cash counts. | Yes |
| `ZREL` | Standard loyalty member release status counted in flash logs. | Yes |

## Reporting Caveats

- Closed reporting spans 2026-08-01 through 2026-08-22 across 44 `pos_s05_z_reports`; simulation timestamp 2026-08-23 15:30:00 contains in-flight daytime activity.
- Daily shift templates run from 05:30 opening through 13:00 midday handover; staff punches outside this template window require supervisor validation.
- Store s05 operates strictly under timezone `America/Los_Angeles`; do not aggregate against UTC timestamps without conversion.
- `pos_s05_tickets` revenue ($21,205.78) does not equal tender gross ($22,534.82) due to split tenders and non-ticket transactions.