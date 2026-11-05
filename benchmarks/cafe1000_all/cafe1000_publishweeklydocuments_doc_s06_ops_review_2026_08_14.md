# Store s06 Operations Review - Week Ending 2026-08-14 18:00:00

## Operational Terminology

| Term | Definition |
| --- | --- |
| Throughput | Completed register transactions measured by `receipt_count` (5,124 current vs 5,137 prior week). |
| Sales Variance | Absolute change in `net_sales` between consecutive weekly reporting periods. |
| Cold-Chain Excursion | Temperature violation logged in `temperature_readings` exceeding food safety thresholds. |
| Labor Hours | Aggregate worked shift time logged across `time_punches` and `sched_time_clock`. |

## Metric Formulas and Thresholds

- **Weekly Sales Variance** = `net_sales` (Week ending 2026-08-14) − `net_sales` (Week ending 2026-08-07); store network recorded $60,665.80 vs $47,685.81, a net increase of $12,979.99 (+27.2%).
- **Tax Collection Rate** = SUM(`tax_collected`) ÷ SUM(`net_sales`); current cycle generated $5,157.82 on $60,665.80 (8.50%) versus $4,056.15 on $47,685.81 (8.51%).
- **Throughput Variance** = `receipt_count` (current) − `receipt_count` (prior); throughput decreased by 13 tickets (5,124 vs 5,137).
- **Refrigeration Integrity** = COUNT(`temperature_excursions`); acceptable target is 0 across all 896 recorded `temperature_readings`.

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Register drawer closed and validated via `pos_z_reports` | Yes |
| `ACTIVE_L2` | Operational IoT monitoring device connected and transmitting | Yes |
| `VOID` | Cancelled order before payment capture (`pos_voids_raw`) | No |
| `REFUND` | Settled transaction reversed via `refunds` | No |

## Reporting Caveats

- Local extract table `pos_s06_tickets` contains 1,067 tickets ($11,235.44 gross) through 2026-08-13; final weekly values require consolidation via `weekly_store_sales_summary`.
- Database simulation timestamp is 2026-08-14 17:00:00, creating a one-hour offset before the 18:00:00 review cut-off.
- The `temperature_excursions` table contains 0 rows despite 28 events in `iot_alerts`; check raw thresholds on `iot_readings`.
- Shift hours in `int_labor_hours` cover 40 records totalling 2,481.50 hours across stores; query filters must isolate store s06 via `sched_locations`.