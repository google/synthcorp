# Store s07 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue recognized from register close Z-reports in `pos_z_reports` or `pos_s07_z_reports`, excluding line voids and tax. |
| Total Void Count | Count of voided item lines or voided transactions recorded in `pos_voids_raw` and `receipt_voids`. |
| Register Reconciliation | Daily balancing record in `register_reconciliations` matching drawer cash and tenders to expected POS totals. |

## Bespoke Metric Formulas

- **Flash Net Sales (Store s07)** = SUM(`zrel_net_sales`) from daily flash feeds; equals $716.15 for `store_id = 7` across 8 `pos_s07_z_reports` periods.
- **Void Count** = COUNT(`receipt_voids.id`) or COUNT(`pos_voids_raw.id`); Store s07 reports `void_count = 0` in flash summary despite 75 system-wide `receipt_voids` and 55 `pos_voids_raw`.
- **Register Variance** = SUM(`register_reconciliations.closing_balance`) − SUM(`register_reconciliations.expected_balance`) across 90 `register_reconciliations` rows.
- **Tender Coverage Ratio** = SUM(`pos_s07_tenders.amount`) ÷ SUM(`pos_s07_tickets.total`); for Store s07, $3,340.42 tenders across 327 records over $3,107.85 ticket total across 337 records (ratio 1.0748).

## Status Encodings

| Stored value | Meaning | Counts toward flash net sales |
| --- | --- | --- |
| `ZREL` | Z-Report End-of-Day Released Sales; primary flash revenue record | Yes |
| `VOID` | Cancelled line or aborted ticket in `pos_voids_raw`; zero recorded for s07 flash | No |
| `REFUND` | Post-tender reversal in `refunds` (8 total rows system-wide, $24.00) | No |

## Reporting Caveats

- `pos_s07_tickets` contains 337 rows ($3,107.85 total), but `pos_s07_tenders` contains only 327 rows ($3,340.42 total), reflecting split tenders or unclosed tickets.
- Store s07 flash void count is 0 in `view_daily_sales_flash_summary_2026_08_01` through `2026_08_05`, bypassing local line corrections.
- Operational window for POS Z-reports covers 2026-08-01 through 2026-08-04, while simulation timestamp is 2026-08-05 15:30:00.
- All store daily timestamps operate in `America/Los_Angeles`; overnight batches closing after midnight fall into the subsequent business day.