# Store s02 Shift Handover Reference Note

Store s02 operational summary as of simulation timestamp 2026-08-24 15:30:00 (`America/Los_Angeles`).

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS terminal drawer lifecycle stored in `register_sessions` (438 chain rows). |
| Midday Handover | Shift transition occurring at 13:00 per `shift_templates` (span 05:30 to 13:00). |
| Drawer Reconciliation | Verified cash count audit recorded in `register_reconciliations` (432 chain rows). |
| Z-Report | Final end-of-day POS settlement; 69 store s02 records in `pos_s02_z_reports` through 2026-08-23. |

## Metric Formulas and Thresholds

- **Ticket Gross Sales** = SUM(`pos_s02_tickets.amount`); total $33,186.34 across 2,953 tickets (average ticket $11.24).
- **Tender Gross Value** = SUM(`pos_s02_tenders.amount`); total $35,205.12 across 2,848 transactions (average $12.36).
- **Item Sales Value** = SUM(`pos_s02_ticket_items.amount`); total $34,268.85 across 7,547 lines (average $4.54).
- **Cash Variance Alert** = Cash drawer count minus calculated session cash (`int_cash_variances`); flags any deviation from $0.00 (chain average -$0.13 across 288 records, totaling -$37.00).
- **Staff Coverage Compliance** = COUNT(`time_punches`) ÷ COUNT(`shift_assignments`); target 1.00 (1,476 scheduled assignments matched by 1,476 punches and 1,476 break records).

## Status Encodings

| Stored Code | Meaning | Included in Revenue |
| --- | --- | --- |
| `ACTIVE` | Terminal online and session currently open for order entry. | Yes |
| `RECONCILED` | Register drawer balanced and verified against `cash_drawer_counts`. | Yes |
| `CLOSED` | Shift finalized and settled; triggers POS export batch and Z-report. | Yes |
| `VOID` | Cancelled line or order in `receipt_voids` (358 chain rows). | No |

## Reporting Caveats

- At 2026-08-24 15:30:00, midday shift handover is completed, but daily Z-reports remain unclosed (`pos_s02_z_reports` contains 69 records through 2026-08-23 only).
- All shift templates and punch stamps evaluate against local store timezone `America/Los_Angeles`.
- Store s02 midday food safety review logged 1 inspection event for 2026-08-24 in `view_food_safety_log_summary_2026_08_24`.
- Store gross ticket totals exclude void events; 358 network void occurrences must not be joined to completed sales.