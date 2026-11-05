# Store s05 Staff Meeting Minutes - Week Ending 2026-08-07 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Dial-In Shot | Morning grinder calibration test logged in `grinder_calibrations`; target extraction between 18.0 and 38.0 seconds. |
| Shift Allocation | Work interval scheduled via `shift_templates` (opening template 05:30, closing template 13:00) and recorded in `shift_assignments`. |
| Waste Log | Wastage event recorded in `waste_log` tracking discarded espresso doses, milk spoilage, and failed extractions. |
| Register Reconciliation | Daily shift balancing entry tying `pos_s05_tickets` and `pos_s05_tenders` to POS batch closures. |

## 2. Metric Formulas and Operational Thresholds

- **Average Ticket Value** = SUM(`pos_s05_tickets.total_amount`) ÷ COUNT(`pos_s05_tickets.ticket_id`); store s05 achieved $9.17 across 514 completed tickets ($4,711.37 total revenue).
- **Items Per Ticket** = COUNT(`pos_s05_ticket_items.item_id`) ÷ COUNT(`pos_s05_tickets.ticket_id`); store s05 ran at 2.21 items per ticket (1,137 total items valued at $4,846.00).
- **Tender Realization Rate** = SUM(`pos_s05_tenders.amount`) ÷ COUNT(`pos_s05_tenders.tender_id`); store s05 processed 497 settlements averaging $10.08 ($5,010.89 total tender volume).
- **Dial-In Extraction Window** = Extraction time in seconds recorded in `grinder_calibrations`; strict tolerance is 18.0s to 38.0s before service commences.

## 3. Reporting Caveats

- Register reconciliations for store s05 cover 12 Z-reports logged between 2026-08-01 and 2026-08-06; 2026-08-07 closing figures remain unbatched as of 17:00:00.
- Chain-wide labor synchronizes exactly 417 shift assignments, 417 time punches, and 417 break records across 9 shift templates under the `America/Los_Angeles` timezone.
- Equipment water filtration service completed 16 filter exchanges chain-wide on 2026-08-07, requiring waste purges prior to baseline shot dial-in.
- Chain inventory waste tracking logged 30 entries in `waste_log` across all network stores during the active week.