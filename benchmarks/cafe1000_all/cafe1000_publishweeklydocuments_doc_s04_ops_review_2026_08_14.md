# Store s04 Operations Review - Week Ending 2026-08-14 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Throughput | Completed ticket count captured in `receipt_count` or `pos_s04_tickets`. |
| Net Sales | POS revenue from `net_sales` excluding `tax_collected`, aggregated by week. |
| Food Safety Log | Compliance monitoring rows from `temperature_readings` and `sanitation_checks`. |
| Scheduled Labor | Work duration calculated via `shift_assignments` and verified by `time_punches`. |

## Metrics & Thresholds

- **Weekly Sales Variance** = (`net_sales` [curr] − `net_sales` [prior]) ÷ `net_sales` [prior]. Week ending 2026-08-14 posted $60,665.80 vs prior $47,685.81 (+27.22%).
- **Ticket Throughput Volume** = SUM(`receipt_count`); 5,124 receipts for 2026-08-08..2026-08-14 vs 5,137 receipts for 2026-08-01..2026-08-07 (`pos_s04_tickets` has 1,114 raw tickets).
- **Effective Tax Rate** = `tax_collected` ÷ `net_sales`. Recorded $5,157.82 on $60,665.80 (8.50%) vs prior week $4,056.15 on $47,685.81 (8.51%).
- **Sanitation Monitoring Volume** = COUNT(`sanitation_checks`) (224 records) + COUNT(`temperature_readings`) (896 records); alert threshold is > 0 unresolved excursions.
- **Labor Productivity** = `net_sales` ÷ SUM(`int_labor_hours`); store operations benchmark threshold is ≥ $24.00/hr.

## Status Encodings

| Stored Value | Meaning | Counts Toward Review |
| --- | --- | --- |
| `ZREL` | Reconciled register batch / valid customer release | Yes |
| `ACTIVE_L2` | Active store location status under Tier 2 operations | Yes |
| `PASS` | Inspection standard met during sanitation audit | Yes |
| `FAIL` | Sanitation failure or inspection finding logged for correction | No |

## Reporting Caveats

- POS Z-reports (`pos_s04_z_reports`, 26 records) run through 2026-08-13, preceding the 2026-08-14 18:00:00 review timestamp.
- Health inspection records contain 1 inspection dated 2026-08-10 10:00:00 with 3 entries in `inspection_findings` dated 2026-08-11.
- All store hours and shifts evaluate against `America/Los_Angeles` local time.
- Week-over-week analysis contrasts 2026-08-01..2026-08-07 directly against 2026-08-08..2026-08-14.