# Store s06 Opening and Closing Checklist Reference

Operational checklist covering shift opening, register settlement verification, and sanitation routines for store s06 across the August 2026 reporting window (2026-08-01 through 2026-08-21).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register settlement generated in `pos_s06_z_reports` (40 reports logged) and `pos_z_reports`. |
| Tender Reconciliation | Matching collected tenders from `pos_s06_tenders` ($19,869.19 across 1,632 tenders) against register drawer counts. |
| Sanitation Check | Routine food safety check stored in `sanitation_checks` (336 chain-wide records) and `temperature_readings` (1,345 records). |
| Dial-in Wastage | Morning espresso grinder calibration waste logged prior to opening, tracked in `grinder_calibrations` (range 15.0–38.0). |

## 2. Bespoke Metrics & Thresholds

- **Ticket Average** = SUM(`pos_s06_tickets.gross_amount`) ÷ COUNT(`pos_s06_tickets.ticket_id`). Store s06 benchmark is $11.03 (1,692 tickets totaling $18,671.20).
- **Line Item Yield** = COUNT(`pos_s06_ticket_items.item_id`) ÷ COUNT(`pos_s06_tickets.ticket_id`). Store s06 baseline is 2.51 items/ticket (4,248 items totaling $19,232.50).
- **Tender Variance** = SUM(`pos_s06_tenders.amount`) − SUM(`pos_s06_tickets.gross_amount`). Normal threshold is within ±$0.10 per session; store s06 tenders sum to $19,869.19.
- **Grinder Calibration Boundary** = Burrs calibrated within setting window 15.0 to 38.0 during opening checklist; readings outside this require equipment re-zeroing.

## 3. Status Encodings

| Stored value | Meaning | Counts in Completed Settlement |
| --- | --- | --- |
| `pos_s06_z_reports` | Reconciled register batch report (40 records, 2026-08-01 to 2026-08-20). | Yes |
| `int_cash_variances` | Over/short drawer discrepancy (234 records, net $-18.00 across network). | Yes |
| `sanitation_checks` | Sanitation routine logged (336 records). | Yes |
| `receipt_voids` | Item cancelled prior to drawer close (316 chain records). | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 records; completion compliance relies on `pos_s06_z_reports` and `sanitation_checks`.
- Store s06 POS activity extends through 2026-08-20 in `pos_s06_z_reports` (40 reports), while general receipts log through 2026-08-21 15:30:00.
- POS sync failures (`pos_sync_errors`, 10 rows) must be checked before verifying register drawer balance against `card_settlements`.