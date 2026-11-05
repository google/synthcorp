# Franchise Data Integration & Feed Architecture Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Franchise Ingestion Table | One of 48 dedicated tables partitioned across franchisees `f01` through `f12` for sales, labor, inventory, and weekly pack feeds. |
| Daily Grain Invariant | Structural constraint requiring franchise sales to exist strictly at daily store summary level (`net_sales`), with zero line-item tables. |
| Company Receipt | Transaction record in `receipts` (11 rows, $0.00 total) and `receipt_lines` (11 rows) covering company-operated units only. |
| Weekly Pack | Aggregated reporting bundle table (`fr_<franchisee_code>_weekly_pack`) submitted weekly by franchisees `f01`–`f12`. |

## 2. Metric Formulas

- **Chain-Wide Sales** = SUM(company store `receipts.subtotal`) + SUM(franchise `net_sales` across all active `fr_<franchisee_code>_daily_sales`); line-item unioning is prohibited.
- **Franchise Daily Net Sales** = SUM(`net_sales`) from `fr_<franchisee_code>_daily_sales` grouped by `store_id` and `sales_date`.
- **Weekly Pack Sales Variance** = `reported_sales` − SUM(`daily_sales`) reading `fr_<franchisee_code>_weekly_pack`; audit threshold is any variance ≠ 0.00.

## 3. Feed Table Architecture

| Stored Table Pattern | Meaning / Content | Counts Toward Sales |
| --- | --- | --- |
| `fr_<franchisee_code>_daily_sales` | Daily store sales summary for `f01` through `f12` (0 rows) | Yes |
| `fr_<franchisee_code>_daily_labor` | Daily store labor summary for `f01` through `f12` (0 rows) | No |
| `fr_<franchisee_code>_daily_inventory` | Daily store inventory movements for `f01` through `f12` (0 rows) | No |
| `fr_<franchisee_code>_weekly_pack` | Franchisee weekly reporting bundle for `f01` through `f12` (0 rows) | No |

## 4. Reporting Caveats

- Never query `receipt_lines` for franchise performance; line-item tables exist strictly for company stores.
- Centralized tables `franchise_daily_sales_reports` (0 rows) and `franchise_weekly_packs` (0 rows) are unpopulated; queries must target the 48 per-franchisee tables directly.
- The 12 agreements in `franchise_agreements` and 12 territories in `franchise_territories` all date to 2026-01-15 across 20 total stores.
- Cross-store sales aggregations must sum company receipts and franchise daily `net_sales` using `COALESCE` to handle disparate feed schemas.