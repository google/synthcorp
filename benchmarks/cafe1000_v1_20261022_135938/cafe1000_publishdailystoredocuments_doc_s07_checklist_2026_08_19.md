# Store s07 Opening and Closing Operations Reference

Operational baseline for Store s07 between 2026-08-01 and 2026-08-18: 1,510 POS tickets ($15,999.52 gross), 1,457 tenders ($17,029.71 gross), and 36 register Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Task | Opening shift execution verified against shift template start times (earliest `05:30`). |
| Z-Report | Final end-of-day register settlement balancing cash and card tenders in `pos_s07_z_reports`. |
| Sanitation Check | Daily hygiene and food safety routine stored network-wide in `sanitation_checks` (304 rows). |
| Cash Settlement | Reconciled register drawer balance matching `cash_drawer_counts` to `pos_s07_tenders`. |

## 2. Bespoke Metrics & Thresholds

- **Register Cash Variance** = `actual_amount` − `expected_amount` in `register_reconciliations`; net variance logged at `$-23.00` across 198 rows in `int_cash_variances`.
- **Ticket Item Attach Rate** = COUNT(`item_id`) ÷ COUNT(`ticket_id`) using `pos_s07_ticket_items` (3,646 rows) and `pos_s07_tickets` (1,510 rows), averaging 2.41 items/ticket.
- **Tender Balancing Ratio** = SUM(`amount`) in `pos_s07_tenders` ($17,029.71) ÷ SUM(`total_amount`) in `pos_s07_tickets` ($15,999.52), resolving to 1.064 across 1,457 tenders.
- **Grinder Calibration Tolerance** = `calibration_setting` from `grinder_calibrations`; morning dial-in values must sit strictly within the operational band of [15.0, 38.0].

## 3. Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `ZREL` | Register session closed and reconciled via completed Z-report. | Yes |
| `ACTIVE_L2` | Drawer count open or pending intermediate shift changeover. | No |
| `PASS` | Sanitation check routine completed within food safety standards. | Yes |
| `FAIL` | Sanitation failure requiring remediation before trading. | No |

## 4. Reporting Caveats

- POS tables `pos_s07_tickets` and `pos_s07_z_reports` cover up to 2026-08-18; records for 2026-08-19 remain unbatched as of simulation timestamp 2026-08-19 15:30:00.
- Operational checklists rely directly on `sanitation_checks` and `pos_s07_z_reports`; `store_tasks` and `store_task_completions` contain 0 rows.
- Store s07 maintains exactly 36 Z-reports across 18 active trading days (2 balanced session reports per calendar day).
- Delivery partner payouts (`dd_payouts`, `ue_settlements`) clear weekly (latest 2026-08-14 16:50:00) and must not be included in in-store daily cash drawer settlements.