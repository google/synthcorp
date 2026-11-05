# Store s05 Shift Handover Note

Midday operational summary for store s05 as of simulation timestamp 2026-08-16 15:30:00 (timezone: America/Los_Angeles).

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active or closed POS drawer period mapped to `register_sessions` (288 systemwide rows). |
| Handover Summary | Midday reconciliation comparing register sales against physical drawer cash counts. |
| Z-Report | Terminal end-of-day or shift closeout record stored in `pos_z_reports` / `pos_s05_z_reports`. |
| Tender Reconciliation | Matching raw tenders (`pos_s05_tenders`) to ticket totals (`pos_s05_tickets`). |

## Bespoke Formulas & Thresholds

- **Ticket Gross Variance** = SUM(`pos_s05_tenders.amount`) - SUM(`pos_s05_tickets.total_amount`). At store s05, tenders total $13,891.55 across 1,214 tenders versus $13,159.56 across 1,259 tickets (variance: +$731.99).
- **Average Ticket Size** = SUM(`pos_s05_tickets.total_amount`) ÷ COUNT(`pos_s05_tickets.id`). Cumulative average is exactly $10.45 ($13,159.56 total across 1,259 tickets).
- **Line Item Price Average** = SUM(`pos_s05_ticket_items.amount`) ÷ COUNT(`pos_s05_ticket_items.id`). Evaluates to $4.48 across 3,021 ticket item records ($13,528.25 total).
- **Tender Run Rate** = SUM(`pos_s05_tenders.amount`) ÷ COUNT(`pos_s05_tenders.id`). Averages $11.44 per tender.

## Status Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `pos_s05_z_reports` | Closed Z-report sessions (30 stored records through 2026-08-15). | Yes |
| `pos_sync_errors` | Unresolved POS transaction sync exceptions (7 systemwide rows). | No |
| `receipt_voids` | Voided line or receipt events (240 systemwide rows). | No |
| `refunds` | Processed transaction reversals (32 systemwide rows, $168.00 total). | No |

## Reporting Caveats

- `pos_s05_z_reports` records cover 2026-08-01 through 2026-08-15; midday shift handover on 2026-08-16 precedes final daily Z-report generation.
- Store staffing hours and breaks derive from `sched_time_clock` (905 systemwide records) rather than `store_tasks`, which currently holds 0 rows.
- 1,259 store s05 tickets generated 3,021 line item rows, reflecting an attach rate of 2.40 items per ticket.
- Cash drawer reconciliations in `register_reconciliations` (288 rows systemwide) align to the 288 `cash_drawer_counts` entries.