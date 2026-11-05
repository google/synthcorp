# Store s03 Opening and Closing Operations Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Verifies morning shift (starts 05:30 in `shift_templates`), dial calibration, and initial `cash_drawer_counts`. |
| Z-Report | Final register settlement verification; stored in `pos_s03_z_reports` (6 records, 2026-08-01 to 2026-08-03). |
| Sanitation Check | Hygiene inspection logged in `sanitation_checks` (64 records across network) alongside `temperature_readings` (256 records). |
| Register Reconciliation | End-of-session drawer balancing record matching `register_sessions` against tender totals. |

## 2. Metric Formulas & Thresholds

- **Tender Variance** = SUM(`pos_s03_tenders.amount`) − SUM(`pos_s03_tickets.total_amount`). Store s03 baseline: $2,651.67 tender gross (243 rows) vs $2,488.69 ticket gross (252 rows).
- **Average Ticket Value** = SUM(`pos_s03_tickets.total_amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Store s03 standard is $9.88.
- **Grinder Calibration Setting** = Reading in `grinder_calibrations.setting`; operational tolerance threshold strictly spans 18.0 to 38.0.
- **Drawer Reconciliation Balance** = COUNT(`register_reconciliations.id`) ÷ COUNT(`cash_drawer_counts.id`). Parity benchmark is 1.0 (72 reconciliations to 72 cash drawer counts).

## 3. Settlement & Checklist Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `pos_s03_z_reports` | Verified daily register closeout (6 rows). | Yes |
| `pos_s03_tickets` | Fulfilled sales transactions (252 rows, $2,488.69 gross). | Yes |
| `pos_s03_tenders` | Processed payment records (243 rows, $2,651.67 gross). | Yes |
| `sanitation_checks` | Sanitation routine task logs (64 system-wide rows). | No |

## 4. Reporting Caveats

- Store s03 operates under `America/Los_Angeles` timezone with opening shift templates starting at 05:30.
- `pos_s03_z_reports` entries terminate on 2026-08-03; 2026-08-04 closing records remain unposted as of simulation timestamp 2026-08-04 15:30:00.
- `store_tasks` and `store_task_completions` contain 0 rows; checklist execution queries must join directly to `sanitation_checks`, `grinder_calibrations`, and `register_reconciliations`.
- Ticket count (252) exceeds tender count (243) in store s03 due to multi-item combined receipts or non-tendered exceptions.