# Store s05 Opening and Closing Operational Reference

Operational logging and settlement verification reference for store `s05` covering 2026-08-01 through 2026-08-18.

## Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning setup logged via `shift_templates` (earliest 05:30) and `sanitation_checks`. |
| Register Session | Terminal shift cycle in `register_sessions` (324 chain-wide rows, 2026-08-01 to 2026-08-18). |
| Z-Report | Final end-of-day register closure record in `pos_s05_z_reports` (34 rows for store s05). |
| Sanitation Check | Daily routine verification recorded in `sanitation_checks` (288 chain-wide rows). |

## Bespoke Metric Formulas & Thresholds

- **Register Cash Variance** = `actual_cash` − `expected_cash` from `cash_drawer_counts` and `register_reconciliations`; recorded chain-wide in `int_cash_variances` (180 rows, net amount -$21.00, average -$0.12).
- **Store s05 POS Sales Capture** = SUM(`pos_s05_tickets.amount`); s05 accumulated 1,422 tickets totaling $15,054.51 (average ticket $10.59).
- **Tender Settlement Match** = `pos_s05_tenders.amount` vs. `pos_s05_tickets.amount`; s05 processed 1,373 tenders for $15,916.20 across 3,441 line items ($15,466.50).
- **Sanitation Compliance Ratio** = count of passed checks in `sanitation_checks` ÷ expected routine slots; evaluated against food safety records in `ops_mart_food_safety_daily` (74 rows).

## Status Encodings

| Stored Value | Meaning | Counts in Settlement |
| --- | --- | --- |
| `pos_s05_z_reports` | Verified daily register closeout report (34 stored records). | Yes |
| `card_settlements` | Batch card terminal settlement (144 chain rows, $3,277.57, avg $22.76). | Yes |
| `receipt_voids` | Cancelled pre-tender transaction line (270 total chain rows). | No |
| `refunds` | Reversal of completed ticket (32 chain rows, gross $168.00, avg $5.25). | Deducted |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task compliance must be derived directly from `sanitation_checks` (288 rows) and `register_reconciliations` (324 rows).
- POS Z-reports for store s05 (`pos_s05_z_reports`) span 2026-08-01 through 2026-08-17 (34 rows); simulation timestamp 2026-08-18 15:30:00 does not yet contain close-of-day Z-reports.
- Food safety log summaries for 2026-08-07 and 2026-08-15 contain 0 rows (`view_food_safety_log_summary_2026_08_07`, `view_food_safety_log_summary_2026_08_15`).
- Shift punches align with `sched_shifts` and `time_punches` (1,107 rows), starting at 05:30 shift templates.