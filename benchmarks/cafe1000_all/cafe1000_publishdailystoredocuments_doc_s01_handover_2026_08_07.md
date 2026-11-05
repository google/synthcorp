# Store s01 Shift Handover Note

Midday operational handover and register status log for Store s01 through 2026-08-07 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | A discrete operational window in `register_sessions` tied to a terminal and drawer count. |
| Z-Report | End-of-day register closing report generated in `pos_s01_z_reports` (18 reports across 2026-08-01 to 2026-08-06). |
| Midday Handover | Operational checkpoint executed at shift transition between template windows (05:30 opening to 13:00 midday turnover). |
| Drawer Variance | Net difference between actual currency counted in `cash_drawer_counts` and expected session totals in `register_reconciliations`. |

## 2. Metric Formulas and Operational Thresholds

- **Average Ticket Value** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s01_tickets`; lifetime baseline is $9.45 across 782 tickets ($7,388.30 gross).
- **Item Attach Rate** = COUNT(`item_id`) from `pos_s01_ticket_items` ÷ COUNT(`ticket_id`) from `pos_s01_tickets`; s01 baseline is 2.24 items/ticket (1,754 items / 782 tickets).
- **Tender Realization Ratio** = SUM(`amount`) from `pos_s01_tenders` ÷ SUM(`total_amount`) from `pos_s01_tickets`; baseline is 1.064 ($7,863.55 across 758 tenders).
- **Drawer Discrepancy Threshold** = ABS(`actual_cash` − `expected_cash`) from `cash_drawer_counts`; discrepancies exceeding $10.00 require an immediate incident escalation.

## 3. Register and Session Encodings

| Stored value | Meaning | Included in shift sales |
| --- | --- | --- |
| `OPEN` | Active register session accepting customer tenders. | Yes |
| `RECONCILED` | Closed session balanced via `register_reconciliations`. | Yes |
| `VOID` | Cancelled line or ticket recorded in `receipt_voids` (106 chain-wide). | No |
| `REFUND` | Processed transaction reversal via `refunds` (8 chain-wide, $24.00 total). | No |

## 4. Reporting Caveats

- System date 2026-08-07 represents an active midday state; `pos_s01_z_reports` only contains finalized data through 2026-08-06.
- Staffing records reflect 417 matched rows across `shift_assignments`, `time_punches`, and `break_records`; unpunched midday breaks flag as compliance gaps.
- POS synchronization issues are limited to 2 occurrences in `pos_sync_errors` chain-wide; verify unsynced offline drafts prior to drawer close.
- Food safety checks in `view_food_safety_log_summary_2026_08_07` report 0 rows completed as of 15:30:00.