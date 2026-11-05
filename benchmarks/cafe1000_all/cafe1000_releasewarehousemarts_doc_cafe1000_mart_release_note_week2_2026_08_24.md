# Warehouse Mart Release Note Week 2

## Terminology

| Term | Definition |
| --- | --- |
| ZDIAL | Calibration pour logged during grinder dial-in, tracked in `rpt_dial_in_wastage_daily`. |
| Voided Receipt | Cancelled transaction recorded in `receipt_voids` (358 rows), excluded from sales aggregates. |
| Net Pour Margin | Beverage margin tracked in `rpt_net_pour_margin_daily` net of operational pour costs. |

## Metric Formulas and Thresholds

- **Daily Store Net Sales** (`rpt_daily_sales_by_store`): SUM(`line_amount`) from `receipt_lines` for `receipts` where `receipt_id` is NOT in `receipt_voids`.
- **Net Pour Margin** (`rpt_net_pour_margin_daily`): Beverage revenue minus recipe cost, excluding any pour records tagged with action code `ZDIAL` from the cost subtraction.
- **Dial-in Wastage Cost** (`rpt_dial_in_wastage_daily`): SUM(`waste_cost`) filtered strictly to pours coded `ZDIAL`.

## Status Encodings

| Stored value | Meaning | Included in Aggregates |
| --- | --- | --- |
| `ZDIAL` | Grinder calibration pour | No (omitted from `rpt_net_pour_margin_daily` subtraction) |
| `VOID` | Cancelled receipt in `receipt_voids` | No (omitted from `rpt_daily_sales_by_store`) |
| `COMPLETED` | Fully settled receipt | Yes (included in store sales aggregates) |

## Reporting Caveats

- `rpt_daily_sales_by_store` spans 192 rows (2026-08-01 to 2026-08-23); 358 voided transactions in `receipt_voids` must remain filtered out when verifying gross sales.
- `rpt_net_pour_margin_daily` spans 136 rows (2026-08-08 to 2026-08-23); `ZDIAL` rows are diverted to `rpt_dial_in_wastage_daily` (136 rows) rather than reducing net margin.
- Do not query deprecated table `rpt_daily_sales_by_store_old` (72 rows, 2026-08-08 to 2026-08-16), as it predates the Week 2 void exclusion filter.
- `stg_pos_voids` contains 0 rows; upstream POS void checks must reference `pos_voids_raw` (321 rows) or unified `receipt_voids`.