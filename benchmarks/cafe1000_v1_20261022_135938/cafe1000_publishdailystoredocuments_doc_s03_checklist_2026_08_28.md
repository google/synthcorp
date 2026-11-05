# Store s03 Operational Checklist & Register Settlement Reference

## 1. Operational Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final register settlement report generated at shift close (`pos_s03_z_reports`; 54 rows). |
| Cash Drawer Reconciliation | End-of-shift count validating physical cash against session balances (`cash_drawer_counts`, 504 rows). |
| Sanitation Check | Documented daily opening/closing food contact and facility cleaning routine (`sanitation_checks`, 448 rows). |
| Opening Shift Window | Store operational opening template starting at 05:30 (`shift_templates`, timezone `America/Los_Angeles`). |

## 2. Bespoke Formulas & Thresholds

- **Cash Variance** = `actual_cash_amount` − `expected_cash_amount` from `cash_drawer_counts` and `register_reconciliations`. Company benchmark across 360 recorded events in `int_cash_variances` averages -$0.09 (gross variance -$32.00).
- **Store s03 Tender Capture Rate** = COUNT(`pos_s03_tenders`) ÷ COUNT(`pos_s03_tickets`) = 2,129 ÷ 2,202 (96.68%).
- **Z-Report Settlement Target** = SUM(`gross_amount`) from `pos_s03_z_reports` ($27,519.17 across 54 runs, averaging $524.60 per report).
- **Item-to-Ticket Multiplier** = COUNT(`pos_s03_ticket_items`) ÷ COUNT(`pos_s03_tickets`) = 5,876 ÷ 2,202 (2.67 items/ticket; subtotal $26,675.10).

## 3. Settlement & Checklist Status Encodings

| Stored value | Meaning | Settles register |
| --- | --- | --- |
| `COMPLETED` | Finalized transaction successfully paid and balanced | Yes |
| `VOID` | Cancelled order prior to tender completion (`pos_voids_raw`, 373 rows) | No |
| `REFUND` | Post-settlement customer reversal (`refunds`, 48 rows, $352.00 total) | No |
| `ZREL` | Zero-redemption loyalty activity release flag (`view_member_zrel_count_2026_08_28`) | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task compliance audits must query `sanitation_checks` and `pos_s03_z_reports` directly.
- `pos_s03_z_reports` records cover 2026-08-01 through 2026-08-27; end-of-day checklist records for 2026-08-28 are unfinalized as of simulation timestamp 15:30:00.
- Gross tender in `pos_s03_tenders` ($27,519.17) exceeds ticket totals in `pos_s03_tickets` ($25,911.57) due to tender-level additions and modifiers ($23,210.05 modifier gross network-wide).
- All timestamps evaluate under `America/Los_Angeles`; midnight-adjacent register closings post to the date matching the opening session.