# Warehouse Model Guide: Core Dimensions and Facts (`dim_` / `fct_`)

## Terminology

| Term | Definition |
| --- | --- |
| Fact Shard | Monthly historical table (`fct_*_2026_05`, `fct_*_2026_06`, `fct_*_2026_07`) covering pre-simulation transactions. |
| Shard Offset | Primary key increment (+1M for May, +2M for June, +3M for July) guaranteeing collision-free `UNION ALL` execution. |
| Core Dimension | Entity reference table: `dim_store` (21 rows), `dim_customer` (800 rows), `dim_date` (123 rows), `dim_loyalty_tier` (3 rows). |

## Bespoke Metric Formulas

- **Receipt Average Ticket** = SUM(`gross_amount`) / COUNT(`receipt_id`); evaluates to $9.48 across 6,123 monthly shard records ($58,062.50 gross).
- **Receipt Line Average** = SUM(`line_amount`) / COUNT(`receipt_line_id`); evaluates to $4.35 across 13,758 lines ($59,832.85 gross).
- **Tender Average Ticket** = SUM(`tender_amount`) / COUNT(`tender_id`); evaluates to $10.47 across 5,884 tender transactions ($61,618.45 gross).
- **Online Order Average Ticket** = SUM(`order_amount`) / COUNT(`order_id`); evaluates to $8.42 across 1,723 online orders ($14,508.75 gross).

## Status Code and Category Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Released member state recorded in loyalty ledger checks. | Yes |
| `2026_05` | May fact partition shard; applies key offset +1,000,000. | Yes |
| `2026_06` | June fact partition shard; applies key offset +2,000,000. | Yes |
| `2026_07` | July fact partition shard; applies key offset +3,000,000. | Yes |

## Reporting Caveats

- As of 2026-08-08 13:00:00, base tables `fct_receipts`, `dim_product`, and `dim_employee` have 0 rows; historical reporting requires unioning shard tables (`_2026_05`, `_2026_06`, `_2026_07`).
- All 20 operating stores in `stores` and `dim_store` run under timezone `America/Los_Angeles`.
- Time punch surrogate IDs strictly span 1,000,001–1,000,477 in `fct_time_punches_2026_05`, 2,000,001–2,000,477 in `2026_06`, and 3,000,001–3,000,477 in `2026_07` (477 records each).
- Sharded journal lines (`fct_journal_lines_2026_05/06/07`) maintain exactly 112 records per month with $0.00 net gross balance.