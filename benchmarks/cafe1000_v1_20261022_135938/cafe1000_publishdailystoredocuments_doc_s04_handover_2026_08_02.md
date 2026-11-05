# Store s04 Shift Handover Reference Note

Operational snapshot at 2026-08-02 15:30:00 for store s04 covering register balancing, shift schedules, and equipment parameters.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active register run logged in `register_sessions` (36 chain total), balanced via `register_reconciliations` and `cash_drawer_counts`. |
| Tender Log | Tender receipts captured in `pos_s04_tenders` (79 transactions, $966.53 total). |
| Ticket Item | Line item sold recorded in `pos_s04_ticket_items` (219 rows, $940.75 gross). |
| Z-Report | Final terminal balancing record; exactly 2 rows logged in `pos_s04_z_reports` for 2026-08-01. |

## Bespoke Metric Formulas and Operational Thresholds

- **Average Ticket Value** = SUM(`pos_s04_tickets.total`) ÷ COUNT(`pos_s04_tickets.ticket_id`); store s04 baseline is $10.63 across 86 completed tickets ($914.29 gross).
- **Average Tender Amount** = SUM(`pos_s04_tenders.amount`) ÷ COUNT(`pos_s04_tenders.tender_id`); s04 average is $12.23 across 79 tenders ($966.53 gross).
- **Item Unit Average** = SUM(`pos_s04_ticket_items.amount`) ÷ COUNT(`pos_s04_ticket_items.item_id`); s04 benchmark is $4.30 per line across 219 ticket items.
- **Grinder Calibration Boundary** = Parameter in `grinder_calibrations.setting`; valid operational range is strictly between 18.0 and 35.0.

## Reporting Caveats

- `pos_s04_z_reports` only contains 2 records for 2026-08-01; midday sessions on 2026-08-02 remain open in `register_sessions` until end-of-day reconciliation.
- `pos_s04_tenders` total ($966.53 over 79 rows) exceeds `pos_s04_tickets` total ($914.29 over 86 rows) due to untendered receipts and multi-tender splits.
- Scheduled shift templates span from 05:30 to 13:00; coverage across 2026-08-01 and 2026-08-02 accounts for 122 total `time_punches` and 122 `break_records`.
- Equipment calibration queries must filter `grinder_calibrations` between 18.0 and 35.0; entries outside this range represent unverified settings.