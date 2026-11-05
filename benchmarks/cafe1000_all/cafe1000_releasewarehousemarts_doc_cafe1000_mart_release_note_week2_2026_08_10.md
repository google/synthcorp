# Mart Release Note Week 2

Operational window 2026-08-08 to 2026-08-09. Documents mart adjustments for `rpt_net_pour_margin_daily` and `rpt_daily_sales_by_store`.

## Terminology

| Term | Definition |
| --- | --- |
| ZDIAL | Grinder dial-in calibration pour; captured during equipment calibration and excluded from beverage margin deductions. |
| Voided Receipt | Cancelled or retracted transaction present in `receipt_voids` (151 records); barred from store net sales totals. |

## Bespoke Metric Formulas

- **Daily Net Pour Margin** (`rpt_net_pour_margin_daily`): `SUM(net_amount) - SUM(cost_amount)` from `fct_receipt_lines` where `pour_type != 'ZDIAL'`.
- **Daily Store Sales** (`rpt_daily_sales_by_store`): `SUM(net_amount)` from `fct_receipts` where `receipt_id` is not present in `receipt_voids`.
- **Daily Void Rate** (`rpt_void_rate_daily`): `SUM(void_amount) / SUM(gross_sales)` reading `receipt_voids` and `fct_receipts`; evaluates to $297.00 across 16 mart rows.

## Status Code Encodings

| Stored value | Meaning | Included in aggregation |
| --- | --- | --- |
| `ZDIAL` | Calibration pour from espresso grinder tuning | Excluded from `rpt_net_pour_margin_daily` cogs deduction |
| `VOID` | Nullified ticket matched in `receipt_voids` | Excluded from `rpt_daily_sales_by_store` aggregates |

## Reporting Caveats

- Calibration wastage excluded from `rpt_net_pour_margin_daily` is isolated into `rpt_dial_in_wastage_daily` (16 rows).
- Aggregations in `rpt_daily_sales_by_store` (16 rows) completely filter out the 151 transactions found in `receipt_voids` (131 rows in `pos_voids_raw`).
- Archival tables (`fct_receipts_2026_05`, `fct_receipts_2026_06`, `fct_receipts_2026_07` at 6,123 rows each) do not reflect Week 2 logic.
- Release applies to the 20 physical store units configured in `dim_store`.