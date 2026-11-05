# Store s06 Opening and Closing Checklist Operational Reference

Store s06 operational logs cover 2026-08-01 through 2026-08-14, tracking 1,067 tickets ($11,235.44 gross), 1,032 tenders ($11,912.73), and 26 POS Z-reports.

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report Settlement | End-of-day register closing report in `pos_s06_z_reports` balancing drawer tenders against net sales. |
| Grinder Calibration | Morning dial-in recording setting values between 16.0 and 38.0 in `grinder_calibrations`. |
| Sanitation Check | Daily routine logged in `sanitation_checks` covering food-contact surface wipe-downs and cleanings. |
| Drawer Variance | Difference between physical cash audit in `cash_drawer_counts` and system expected cash in `register_reconciliations`. |

## Metrics and Operational Formulas

- **Register Cash Variance** = `cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`. Store network recorded -$16.00 total variance across 108 records.
- **Grinder Dial-In Threshold** = Morning calibration setting must fall within 16.0 and 38.0 on `grinder_calibrations.calibration_value`.
- **Opening Shift Window** = Shift starts mapped to `shift_templates.start_time` beginning at 05:30.
- **Average Settlement Ticket** = SUM(`pos_s06_tenders.amount`) ÷ COUNT(`pos_s06_tenders.tender_id`), averaging $11.54 across 1,032 tenders.

## Status Encodings

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `ZREL` | Register session reconciled and released to GL. | Yes |
| `ACTIVE_L2` | Active register session awaiting closing drawer count. | No |
| `PASS` | Sanitation check or calibration meets food safety parameters. | Yes |
| `FLAG` | Discrepancy logged; requires supervisor sign-off before closing. | No |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist execution must be audited via `sanitation_checks` (224 rows) and `grinder_calibrations` (226 rows).
- Register Z-reports for store s06 end on 2026-08-13 (26 records); the operational window through 2026-08-14 15:30:00 lacks an evening settlement.
- POS synchronization errors total 7 rows in `pos_sync_errors`, which can cause temporary mismatches between `pos_s06_tickets` and unified tables.
- Do not query `store_task_templates` for completion timestamps; template definitions hold 12 rows but generate no completion logs.