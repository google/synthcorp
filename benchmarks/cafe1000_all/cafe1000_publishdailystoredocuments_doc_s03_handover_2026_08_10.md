# Store s03 Shift Handover Note

Midday handover operational summary for store s03 at 2026-08-10 15:30:00 (America/Los_Angeles).

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | POS till operational session logged in `register_sessions` and tied to `cash_drawer_counts`. |
| Z-Report | POS terminal closure record in `pos_s03_z_reports`; 18 completed runs through 2026-08-09. |
| Grinder Calibration | Operational grind dial setting in `grinder_calibrations`, ranging between 16.0 and 38.0. |
| Inspection Finding | Health compliance infraction stored in `inspection_findings`. |

## Bespoke Metrics

- **Average Ticket Value** = SUM(`pos_s03_tickets.amount`) ÷ COUNT(`ticket_id`). Store s03 baseline is $9.81 across 723 tickets ($7,090.34 gross).
- **Item Attach Rate** = COUNT(`pos_s03_ticket_items.item_id`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Baseline is 2.33 items per ticket (1,686 items, $7,316.25 gross).
- **Tender Capture Volume** = SUM(`pos_s03_tenders.amount`) ÷ COUNT(`pos_s03_tenders.tender_id`). Total of 692 tenders totaling $7,524.91 ($10.87 average).
- **Health Inspection Severity** = COUNT(`inspection_findings.finding_id`) WHERE `inspection_id` links to 2026-08-10 10:00:00 (3 findings logged).

## Status Encodings

| Stored value | Meaning | Counts toward reconciliation |
| --- | --- | --- |
| `OPEN` | Active midday session; drawer unsealed in `register_sessions` | No |
| `CLOSED` | Shift completed; drawer counted in `cash_drawer_counts` | Yes |
| `RECONCILED` | Till matched in `register_reconciliations` | Yes |
| `DISCREPANT` | Variance logged in `int_cash_variances` (network total: -$3.00) | Yes |

## Reporting Caveats

- `pos_s03_z_reports` covers 2026-08-01 through 2026-08-09; midday 2026-08-10 session sales remain open and exclude Z-run totals until end-of-day.
- Opening shift template covers 05:30 to 13:00; coverage handover occurs at 15:30:00 in America/Los_Angeles.
- The 2026-08-10 10:00:00 health inspection logged 3 inspection findings that remain active during this shift.
- Upstream warehouse exports (`pos_export_batches`) execute nightly; analytical tables reflect closed historical dates through 2026-08-09.