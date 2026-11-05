# Store s03 Shift Handover Reference

Simulation state as of 2026-08-08 15:30:00. Cumulative store s03 logs record 560 POS tickets, 1,245 ticket items, 536 tenders, and 14 Z-reports across the 2026-08-01 to 2026-08-07 audit window.

## 1. Operational Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Operational transfer executed between the 05:30 opening shift and the 13:00 afternoon shift template. |
| Z-Report | POS end-of-day register closure record in `pos_s03_z_reports`; exactly 14 runs logged through 2026-08-07. |
| Cash Event | Mid-shift drawer addition or skim recorded prior to `register_reconciliations`. |
| Tender Item | Tender settlement row in `pos_s03_tenders`; total store s03 gross volume is $5,514.50. |

## 2. Shift & Register Metrics

- **Average Ticket Value** = SUM(`amount`) ÷ COUNT(`ticket_id`) from `pos_s03_tickets`; target is $9.00, store s03 achieved $9.25 on $5,177.25 gross volume.
- **Item Price Average** = SUM(`extended_price`) ÷ COUNT(`item_id`) from `pos_s03_ticket_items`; baseline threshold is $4.00, store s03 midday average is $4.28 across 1,245 items.
- **Tender Realization Rate** = SUM(`amount`) from `pos_s03_tenders` ÷ SUM(`amount`) from `pos_s03_tickets`; yields 1.065 ($5,514.50 vs $5,177.25) due to over-tenders and tips.
- **Labor Punch Adherence** = COUNT(`punch_id`) ÷ COUNT(`assignment_id`) across `time_punches` and `shift_assignments`; store threshold is 1.00 (system-wide 477 punches against 477 assignments).

## 3. Register & Session Encodings

| Stored value | Meaning | Counts toward active handover |
| --- | --- | --- |
| `OPEN` | Active register session accepting transactions. | Yes |
| `RECONCILED` | Register closed, counted via `cash_drawer_counts`, balanced in `register_reconciliations`. | No |
| `PENDING_REVIEW` | Midday drawer variance exceeds threshold prior to Z-report generation. | No |
| `SUSPENDED` | POS terminal paused during staff shift turnover. | No |

## 4. Reporting Caveats

- `pos_s03_z_reports` contains 14 rows covering 2026-08-01 through 2026-08-07; midday shift handovers for 2026-08-08 remain unclosed as of 15:30:00.
- `pos_s03_tickets` contains 560 transactions while `pos_s03_tenders` contains 536 records; 24 tickets represent non-tendered, voided, or house-account postings.
- Hourly traffic summaries for store s03 (`hourly_traffic_s03_wk1` through `hourly_traffic_s03_wk4`) contain 0 rows; evaluate traffic via `hourly_traffic_summary` (8 rows).