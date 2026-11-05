# Store s02 Shift Handover Reference

Operational state for Store s02 through simulation timestamp 2026-08-27 15:30:00 (America/Los_Angeles).

## Terminology

| Term | Definition |
| --- | --- |
| Handover Session | A `register_sessions` window closed prior to midday shift change (shift templates 05:30 to 13:00). |
| Z-Report | Final register daily summary from `pos_s02_z_reports` (78 records, 2026-08-01 to 2026-08-26). |
| Tender Balancing | Comparison of `pos_s02_tenders` receipts against drawer drops and card processor records. |
| Dial-In Spec | Grinder setting recorded in `grinder_calibrations` within acceptable range 15.0 to 38.0. |

## Bespoke Formulas and Thresholds

- **Average Ticket Amount** = SUM(`amount`) ÷ COUNT(`ticket_id`) from `pos_s02_tickets`. Store s02 baseline is $11.51 across 3,320 tickets ($38,227.84 gross).
- **Item Attachment Rate** = COUNT(`item_id`) ÷ COUNT(`ticket_id`) using `pos_s02_ticket_items` and `pos_s02_tickets`. Target is 2.61 items/ticket (8,672 items across 3,320 tickets; item gross $39,453.10).
- **Tender Over/Short** = SUM(`amount`) from `pos_s02_tenders` minus SUM(`amount`) from `pos_s02_tickets`. Variance flag triggers if discrepancy is non-zero (chain total in `int_cash_variances` is -$37.00 across 342 rows).
- **Drawer Balancing Rate** = Balanced reconciliations ÷ total sessions. Chain baseline tracks 486 reconciliations in `register_reconciliations` against 492 `register_sessions`.

## Register and Session Status Encodings

| Stored Value | Meaning | Handover Reconciled |
| --- | --- | --- |
| `OPEN` | Active drawer session currently processing POS tenders. | No |
| `CLOSED` | Shift ended; cash counted via `cash_drawer_counts`. | Yes |
| `RECONCILED` | Balanced drawer count matching `register_reconciliations`. | Yes |
| `ZREL` | Validated zero-variance or loyalty-adjusted session. | Yes |

## Reporting Caveats

- Shift coverage follows templates running 05:30 to 13:00; time punches after 13:00 belong to the afternoon shift.
- Historical `pos_s02_z_reports` span 2026-08-01 through 2026-08-26; midday numbers for 2026-08-27 remain unbatched until drawer close.
- Cumulative `pos_s02_tenders` ($40,619.82 across 3,209 records) exceeds ticket totals ($38,227.84) due to tip and fee accounting.
- Sanitation checks and calibration logs must be timestamped before 15:30:00 to post to midday compliance reports.