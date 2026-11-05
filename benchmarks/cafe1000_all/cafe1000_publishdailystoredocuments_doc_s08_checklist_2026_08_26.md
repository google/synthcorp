# Store s08 Operational Checklist & Settlement Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning prep procedures aligned to the earliest shift template window (05:30). |
| Register Settlement | End-of-day register batch verification recorded in `pos_s08_z_reports` (50 rows). |
| Cash Reconciliation | Drawer count verification matching `cash_drawer_counts` to expected cash tenders. |
| Sanitation Routine | Station sanitization and food safety logging captured in `sanitation_checks` (416 rows). |

## 2. Bespoke Formulas and Thresholds

- **Drawer Cash Variance** = `cash_drawer_counts.closing_amount` − `cash_drawer_counts.expected_amount`; threshold is $0.00 (system records 468 drawer counts).
- **Z-Report Settlement Delta** = SUM(`pos_s08_tenders.amount`) − `pos_s08_z_reports.gross_sales`; Store s08 tender gross is $26,433.71 across 2,123 records.
- **Line Net Revenue Balance** = SUM(`pos_s08_ticket_items.amount`) ($25,538.90, 5,647 lines) − SUM(`pos_s08_tickets.total_amount`) ($24,804.11, 2,199 tickets); variance reflects item discounts.
- **Sanitation Log Rate** = COUNT(`sanitation_checks.check_id`) ÷ store operational days; network total is 416 checks across 26 operational dates (2026-08-01 to 2026-08-26).

## 3. Status Encodings

| Stored value | Meaning | Settled / Valid |
| --- | --- | --- |
| `RECONCILED` | Register balance matches actual drawer counts without variance. | Yes |
| `OVER_SHORT` | Register settlement contains cash variance recorded in `int_cash_variances`. | Yes |
| `COMPLETED` | Operational sanitation or temperature task fully executed. | Yes |
| `OPEN` | Active register session or incomplete checklist awaiting sign-off. | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; operational verification queries must join `sanitation_checks`, `temperature_readings` (1,665 rows), and `pos_s08_z_reports`.
- Store s08 has exactly 50 `pos_s08_z_reports` across 25 operational days (2026-08-01 through 2026-08-25), reflecting exactly 2 register closings per day.
- As of simulation cut-off (2026-08-26 15:30:00), 2026-08-26 closing checklists and Z-reports are open and unposted.
- Average ticket for Store s08 is $11.28 (2,199 tickets), whereas average tender is $12.45 (2,123 tenders) due to split payments and tip pool line additions.