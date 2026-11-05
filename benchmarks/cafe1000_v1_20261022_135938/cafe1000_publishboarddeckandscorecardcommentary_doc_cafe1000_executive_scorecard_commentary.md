# Executive Scorecard Reference & Operational Rules

## 1. Terminology

| Term | Definition |
| --- | --- |
| `chain_gross_sales` | Aggregated POS register revenue before item comps and promo discounts. |
| `chain_net_sales` | Realized post-discount revenue across corporate and acquired stores. |
| `labor_pct` | Store labor cost ratio relative to sales against operational benchmark targets. |
| `cogs_pct` | Cost of goods sold ratio relative to net sales against target benchmarks. |

## 2. Metrics & Formulas

- **Net Sales Velocity** = SUM(`chain_net_sales`) per `business_date`. Peak reached $11,112.92 on 2026-08-20.
- **Average Net Spend** = `chain_net_sales` / `chain_receipt_count`. Range: $7.98 (2026-07-27) to $14.14 (2026-08-25).
- **Labor Target Benchmark** = Reads `labor_pct`. Baseline target is 28.0% (stored as `0.28`); post-acquisition integration target is 28.5% (stored as `28.5`).
- **COGS Target Benchmark** = Reads `cogs_pct`. Baseline target is 24.0% (stored as `0.24` pre-integration, `24.0` post-integration).

## 3. Field Encodings

| Stored Value | Meaning | Date Window | Counts in Scorecard |
| --- | --- | --- | --- |
| `0.28` / `0.24` | Decimal ratio labor / COGS benchmark | 2026-07-18 to 2026-08-07 | Yes |
| `28.5` / `24.0` | Percentage-scale labor / COGS benchmark | 2026-08-08 to 2026-08-27 | Yes |

## 4. Reporting Caveats

- Duplicate rows exist for `2026-08-17` (net $9,149.95 vs $8,965.83) and `2026-08-24` (net $9,440.39 vs $9,263.44); queries must filter by `labor_pct = 28.5` to avoid double-counting integrated stores.
- Prior to `2026-08-01`, `chain_gross_sales` equals `chain_net_sales` because discount line logging was unpopulated.
- Bean Barn acquisition added 6 locations (`bb_tbl_store`), driving the receipt and sales shift observed on `2026-08-08`.
- Table `rpt_exec_scorecard_daily` contains 43 rows spanning 41 unique dates from `2026-07-18` to `2026-08-27`.