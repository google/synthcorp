# Store s01 Staff Meeting Minutes - Week Ending 2026-08-21 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Shift Allocation | Scheduled roster assignment from `shift_templates` spanning 05:30 to 13:00. |
| Dial-In Consistency | Daily espresso grind calibration tracked in `grinder_calibrations` (range 15.0 to 38.0). |
| Modifier Customization | Beverage variation selected from `modifier_options` (11 active options) recorded in `receipt_line_modifiers`. |
| CS Escalation | Frontline customer incident escalated to support, tracked in `cs_escalations` (487 total records). |

## 2. Bespoke Metrics & Thresholds

- **Store s01 Average Ticket** = `pos_s01_tickets.gross_sales` ÷ COUNT(`ticket_id`); benchmarked at $11.01 across 2,605 tickets ($28,674.15 gross volume).
- **Modifier Attach Rate** = SUM(`receipt_line_modifiers.amount`) ÷ COUNT(`receipt_lines`); averages $0.73 across 27,984 customization lines ($20,313.45 gross).
- **Dial-In Waste Cost** = Daily bean calibration scrap captured via `rpt_dial_in_wastage_daily` across 112 store-day runs.
- **Goodwill Recovery Average** = SUM(`goodwill_credits.amount`) ÷ COUNT(`ticket_id`); averages $10.12 across 316 resolutions ($3,197.50 total goodwill).

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Operations |
| --- | --- | --- |
| `ZREL` | Released loyalty member status in `view_member_zrel_count_2026_08_21`. | Yes |
| `05:30` | Earliest morning open shift start in `shift_templates`. | Yes |
| `13:00` | Latest afternoon shift start in `shift_templates`. | Yes |
| `15.0` | Fine grind dial-in floor in `grinder_calibrations`. | Yes |
| `38.0` | Coarse grind dial-in ceiling in `grinder_calibrations`. | Yes |

## 4. Reporting Caveats

- POS end-of-day reconciliation for store s01 covers 60 `pos_s01_z_reports` from 2026-08-01 through 2026-08-20; the 2026-08-21 close is unfinalized at simulation cutoff 17:00:00.
- All store shifts and time-punches are localized to `America/Los_Angeles`.
- Beverage customization training records show only 10 completions in `training_completions` (dated 2026-08-07) across 112 employees.
- Store-level guest feedback cannot be isolated in `survey_responses` (144 responses across 24 surveys) without joining receipt identifiers.