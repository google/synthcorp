# Franchisee f04 Weekly Pack Summary — Reference Note

Week ending 2026-08-07 18:00:00; operational window 2026-08-01 through 2026-08-06 (simulation timestamp 2026-08-07 17:00:00). Covers franchisee `f04` across 6 daily reporting cycles.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Single aggregated franchisee reporting roll-up stored in `fr_f04_weekly_pack` (1 row generated). |
| Net Sales | Sum of daily net register collections across operating dates in `fr_f04_daily_sales`. |
| Royalty Base | Net sales qualifying for royalty calculation before contractual deductions. |
| Daily Inventory Snap | On-hand ingredient tracking log in `fr_f04_daily_inventory` (36 rows recorded across 6 days). |

## 2. Metric Formulas and Thresholds

- **Weekly Net Sales** = SUM(`gross_amount`) from `fr_f04_daily_sales`; equals $328.00 across 6 reporting records (mean $54.67/day).
- **Average Ticket / Daily Amount** = `gross_amount` / `transaction_count`; franchisee f04 averaged $54.67 per daily sales record against network average $56.89 ($4,096.00 across 72 total franchise daily records).
- **Daily Labor Allocation** = SUM(`labor_hours`) in `fr_f04_daily_labor` across 6 daily entries (2026-08-01 through 2026-08-06).
- **Inventory Balance On Hand** = SUM(`closing_stock`) from `fr_f04_daily_inventory` across 36 logged lot-items; threshold audit flagged when closing stock falls below store par level.
- **Royalty Assessment Base** = `gross_amount` mapped to franchise agreement schedule dated 2026-01-15; franchisee f04 reconciles within network total royalty baseline of $61,440.00 across 12 franchisees (`franchise_royalty_summary`).

## 3. Status and Encodings

| Stored Value | Meaning | Counts Toward Royalty Base |
| --- | --- | --- |
| `POSTED` | Daily report audited and included in weekly pack. 6 records in `fr_f04_daily_sales`. | Yes |
| `IN_REVIEW` | Audit pending verification; excluded from current statement draft. | No |
| `VARIANCE_FLAG` | Stock or drawer drift exceeds operational threshold. | No |

## 4. Reporting Caveats

- `franchise_weekly_packs` centrally has 0 rows; weekly summary data is staged locally in `fr_f04_weekly_pack` (1 row).
- Operating dates span 2026-08-01 through 2026-08-06; 2026-08-07 reports close at 18:00:00 and are omitted from this cycle.
- Agreement terms reference base contracts dated 2026-01-15 across all 12 franchise entities.
- Central `franchise_fee_schedules` has 0 rows; calculations use contract defaults.