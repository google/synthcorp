# Store s03 Shift Handover Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Transition point at 2026-08-07 15:30:00 America/Los_Angeles between morning and evening coverage. |
| Z-Report | Final end-of-day register closure record in `pos_s03_z_reports` (12 runs from 2026-08-01 to 2026-08-06). |
| Cash Drawer Reconciliation | Terminal audit record in `register_reconciliations` verifying `cash_drawer_counts`. |
| Tender Settlement | Settled payments in `pos_s03_tenders` totaling $4,731.35 across 458 transactions. |

## Metric Formulas and Thresholds

- **Average Ticket Value** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s03_tickets`; store baseline is $9.29 across 479 tickets ($4,451.96 gross).
- **Item Attach Rate** = COUNT(`item_id`) from `pos_s03_ticket_items` ÷ COUNT(`ticket_id`) from `pos_s03_tickets`; store s03 ratio is 2.24 (1,072 items / 479 tickets).
- **Tender-to-Ticket Ratio** = SUM(`amount`) from `pos_s03_tenders` ÷ SUM(`total_amount`) from `pos_s03_tickets`; flag threshold if > 1.08 (current value: 1.063, $4,731.35 tenders vs $4,451.96 tickets).
- **Grinder Calibration Range** = Setting in `grinder_calibrations` must sit within [18.0, 38.0]; values outside require recalibration prior to shift sign-off.

## Status Encodings

| Stored Value | Meaning | Counts Toward Midday Balance |
| --- | --- | --- |
| `05:30` | Opening shift start time in `shift_templates`. | No |
| `13:00` | Midday shift start time in `shift_templates`. | Yes |
| `OPEN` | Active unclosed register session in `register_sessions`. | Yes |
| `CLOSED` | Balanced register session finalized with Z-report. | Yes |

## Reporting Caveats

- At 2026-08-07 15:30:00, midday shift tickets for 2026-08-07 remain unposted to Z-reports; `pos_s03_z_reports` only indexes 2026-08-01 through 2026-08-06 (12 reports).
- `pos_s03_tickets` lists 479 transactions against 458 tender lines in `pos_s03_tenders`; 21 records represent non-tendered adjustments.
- Two sync errors exist chainwide in `pos_sync_errors`; verify local register queue connectivity before posting drawer counts.
- Chain tip pool allocations from `tip_pools` (56 batches, $8,536.17) process at close-of-day and must not be deducted from midday cash drawer counts.