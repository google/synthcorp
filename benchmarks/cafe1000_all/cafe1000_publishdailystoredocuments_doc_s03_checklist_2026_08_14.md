# Store s03 Opening and Closing Checklist Operational Reference

Operational baseline for Store s03 covering shift open procedures, drawer reconciliation, and daily sanitization routines through simulation timestamp 2026-08-14 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register closing report in `pos_s03_z_reports`; 26 total records. |
| Open Verification | Opening drawer audit executed prior to the 05:30 opening shift template. |
| Register Settlement | Balancing of tender amounts against terminal totals in `register_reconciliations`. |
| Sanitation Check | Food safety and surface cleaning logs stored in `sanitation_checks` (224 chain rows). |

## 2. Metrics & Formulas

- **Register Cash Variance** = `cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount` (Tolerance threshold = $0.00; chain volume = 252 reconciliation runs).
- **Settlement Capture Rate** = `pos_s03_tenders` gross amount ÷ `pos_s03_tickets` gross amount ($11,646.62 ÷ $10,969.19 across 1,015 tenders and 1,056 tickets).
- **Average Ticket Value (s03)** = `pos_s03_tickets.amount` ÷ record count (Exact baseline: $10.39 across 1,056 tickets).
- **Z-Report Generation Compliance** = COUNT(`pos_s03_z_reports.report_id`) ÷ (Operational Days × Registers) (26 reports across 13 active days, 2026-08-01 to 2026-08-13).

## 3. Settlement & Task Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `BALANCED` | Drawer count matches terminal expected total exactly ($0.00 variance). | Yes |
| `OVER` | Cash count exceeds terminal closing summary. | Yes |
| `SHORT` | Cash count falls below terminal closing summary. | Yes |
| `PENDING` | Active session open; checklist or Z-report not yet finalized. | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist execution verification depends strictly on physical sign-offs, `pos_s03_z_reports`, and `sanitation_checks`.
- Store s03 operational tables cover 2026-08-01 through 2026-08-13; closing records for 2026-08-14 were unfinalized at the 15:30:00 simulation cutoff.
- `pos_s03_tenders` volume (1,015 records) is less than `pos_s03_tickets` (1,056 records) due to 41 untendered or voided transactions.
- Temperature and sanitation audits rely on chain-level tables (`temperature_readings` = 896 rows, `sanitation_checks` = 224 rows) and must be filtered by equipment and location tags.