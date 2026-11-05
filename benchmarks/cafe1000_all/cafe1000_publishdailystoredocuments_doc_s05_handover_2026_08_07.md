# Store s05 Shift Handover Reference

Operational state for Store s05 at simulation timestamp 2026-08-07 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register session | Continuous drawer interval in `register_sessions`, balanced in `register_reconciliations`. |
| Z-Report | End-of-day register closure record stored in `pos_z_reports` and `pos_s05_z_reports`. |
| Shift template | Predefined staffing schedule interval in `shift_templates` (05:30 to 13:00 window). |
| Midday handover | Operational transition at 15:30:00 summarizing morning coverage, drawer status, and open POS tickets. |

## 2. Metric Formulas and Thresholds

- **Gross register sales** = SUM(`amount`) FROM `pos_s05_tickets`; totals $4,711.37 across 514 tickets through midday 2026-08-07.
- **Average ticket size** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) FROM `pos_s05_tickets`; store s05 benchmark is $9.17 per ticket.
- **Tender volume** = SUM(`amount`) FROM `pos_s05_tenders`; totals $5,010.89 across 497 transactions (avg $10.08).
- **Item attach rate** = COUNT(`line_id`) FROM `pos_s05_ticket_items` ÷ COUNT(`ticket_id`) FROM `pos_s05_tickets`; s05 averages 2.21 items/ticket (1,137 items / 514 tickets, avg $4.26/item).

## 3. Operational Coverage and Shift State

- Store s05 completed 12 Z-reports in `pos_s05_z_reports` spanning 2026-08-01 through 2026-08-06; 2026-08-07 midday sessions remain open.
- Staffing records show 417 `shift_assignments`, 417 `time_punches`, and 417 `break_records` across 112 employees system-wide.
- Network reliability reflects 2 sync errors recorded in `pos_sync_errors`.
- Food safety tracking contains 112 sanitation checks and 448 temperature readings logged between 2026-08-01 and 2026-08-07.

## 4. Reporting Caveats

- `pos_s05_z_reports` covers closed business dates up to 2026-08-06; 2026-08-07 intraday sales must be queried from `pos_s05_tickets`.
- Total tenders ($5,010.89) exceed ticket gross ($4,711.37) due to tip capture and split payments in `pos_s05_tenders`.
- Shift assignments operate in America/Los_Angeles local time; time punches align with 05:30 template starts.
- Food safety view `view_food_safety_log_summary_2026_08_07` contains 0 rows as of the 15:30:00 timestamp.