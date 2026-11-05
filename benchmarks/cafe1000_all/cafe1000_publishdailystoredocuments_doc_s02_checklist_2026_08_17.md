# Store s02 Opening and Closing Checklist Reference

Operational checklist rules, settlement balancing, and sanitation controls for Store s02 through simulation cutoff 2026-08-17 15:30:00.

## 1. Business Terminology

| Term | Definition |
| --- | --- |
| Z-Report | POS end-of-day register closing settlement (`pos_s02_z_reports`; 48 records between 2026-08-01 and 2026-08-16). |
| Grinder Calibration | Morning dialing-in task verifying burr settings within calibrated tolerance (15.0 to 38.0). |
| Cash Drawer Count | Physical opening float and closing cash tally recorded in `cash_drawer_counts`. |
| Sanitation Check | Food-safety opening/midday/closing routine logged in `sanitation_checks` (272 total chain records). |

## 2. Settlement & Verification Formulas

- **Register Cash Variance** = `counted_amount` − `expected_amount` from `cash_drawer_counts` and `register_reconciliations`; must balance to $0.00 (`int_cash_variances` tracks variances).
- **Z-Report Tender Reconciliation** = SUM(`pos_s02_tenders.amount`) − SUM(`pos_s02_z_reports.total_tender`); must equal 0. Store s02 tenders total 1,916 rows ($22,019.97 gross).
- **Ticket Item Settlement Balance** = SUM(`pos_s02_ticket_items.price`) vs SUM(`pos_s02_tickets.total_amount`). Store s02 ticket items record 4,773 rows ($21,458.95) against 1,996 tickets ($20,798.50).
- **Dial-in Wastage** = Extracted coffee volume recorded in `rpt_dial_in_wastage_daily` prior to the 05:30 opening shift template start.

## 3. Checklist & Status Encodings

| Stored value | Meaning | Settled / Valid |
| --- | --- | --- |
| `05:30` | Earliest scheduled opening shift per `shift_templates`. | Yes |
| `13:00` | Latest closing shift template handoff per `shift_templates`. | Yes |
| `15.0` | Minimum allowable grinder dial-in calibration (`grinder_calibrations`). | Yes |
| `38.0` | Maximum allowable grinder dial-in calibration (`grinder_calibrations`). | Yes |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task verification relies directly on `pos_s02_z_reports` (48 rows), `sanitation_checks`, and `temperature_readings` (1,088 rows).
- Store s02 closing settlement is available only through 2026-08-16; 2026-08-17 closing remains open at 15:30:00 simulation timestamp.
- Total tender gross ($22,019.97) exceeds ticket net ($20,798.50) due to customer tips and split tenders across 1,916 `pos_s02_tenders` entries.
- Water filtration logs (`water_filter_changes`, 32 rows) are logged weekly on Fridays (2026-08-07 and 2026-08-14) and must not be queried on daily opening checklists.