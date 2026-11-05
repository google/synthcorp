# Store s04 Opening and Closing Operational Reference

Operational parameters for Store s04 covering opening verification, register settlement, and sanitation routines through simulation timestamp 2026-08-06 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register settlement summary stored in `pos_s04_z_reports` (10 completed reports). |
| Drawer Reconciliation | Matching physical counts in `cash_drawer_counts` against ledger totals in `register_reconciliations`. |
| Grinder Calibration | Morning espresso grind setting recorded in `grinder_calibrations` (operational dial range 18.0 to 38.0). |
| Sanitation Check | Food safety and surface hygiene inspection recorded in `sanitation_checks`. |

## Metrics

- **Register Cash Variance** = `cash_drawer_counts.counted_amount` − `cash_drawer_counts.expected_amount`. Tolerable threshold is $0.00; variances exceeding ±$5.00 require manager sign-off.
- **Tender Balance Accuracy** = SUM(`pos_s04_tenders.amount`) − SUM(`pos_s04_tickets.total_amount`). Store s04 logged 409 tickets ($4,046.97) against 384 tenders ($4,258.14).
- **Sanitation Compliance** = Completed checks ÷ expected scheduled checks. Chain-wide baseline is 96 logged records in `sanitation_checks` between 2026-08-01 and 2026-08-06.
- **Refrigeration Hold Temperature** = Logged value in `temperature_readings.temp_value`. Target range is 34.0°F to 40.0°F across 384 logged network readings.

## Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `OPEN` | Shift initialized; drawer float deployed during shift window (earliest template: 05:30). | No |
| `CLOSED` | Shift ended; Z-report generated, 10 records finalized in `pos_s04_z_reports`. | Yes |
| `RECONCILED` | Balanced drawer count matching register session totals across 108 network sessions. | Yes |
| `VARIANCE_FLAG` | Discrepancy identified between `pos_s04_tenders` and drawer counts; triggers audit review. | Yes |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task auditing must reference `sanitation_checks` and `pos_s04_z_reports`.
- Store s04 completed Z-reports span 2026-08-01 through 2026-08-05; trade on 2026-08-06 is active and unclosed as of 15:30:00.
- `pos_s04_ticket_items` contains 961 items ($4,162.25) across 409 tickets ($4,046.97); item gross excludes order-level promotional discounts.
- All 18 chain terminals enforce opening shifts via `shift_templates` beginning at 05:30 and closing transitions through 13:00.