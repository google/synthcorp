# Head Office Consolidated Chain Sales Flash (16:00 Cutoff)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Chain Net Sales | Combined company-store ZREL sales and franchise net sales received before 16:00:00. |
| In-Hand Report | Franchise daily sales report submitted to Head Office on or before 16:00:00 cutoff. |
| Late Report | Franchise report received after 16:00:00; excluded from flash and deferred to next cycle. |
| ZREL Subtotal | POS Z-report released net sales total from company-operated store registers. |

## 2. Bespoke Metrics & Formulas

- **Company Store ZREL Subtotal** = SUM(`net_sales`) FROM `pos_z_reports` WHERE `status = 'ZREL'` grouped by region (`North`, `South`, `Central`).
- **Franchise Flash Subtotal** = SUM(`net_sales`) FROM `franchise_daily_sales_reports` WHERE `report_date = '2026-08-26'` AND `submitted_at <= '2026-08-26 16:00:00'`.
- **Consolidated Chain Net Sales** = Company Store ZREL Subtotal + Franchise Flash Subtotal. Threshold: excludes franchise reports where `submitted_at > '2026-08-26 16:00:00'`.

## 3. Status Code Encodings

| Stored value | Meaning | Counts toward flash |
| --- | --- | --- |
| `ZREL` | Register Z-report released and reconciled for company store. | Yes |
| `ON_TIME` | Franchise daily report submitted on or before 16:00:00 cutoff. | Yes |
| `LATE` | Franchise report timestamped after 16:00:00; rolled to next cycle. | No |
| `PENDING` | Outstanding report not yet received from franchisee. | No |

## 4. Reporting Caveats

- `franchise_daily_sales_reports` holds 300 rows ($17,376.00 total) through 2026-08-25; any 2026-08-26 report arriving past 16:00:00 is omitted from the flash.
- Company-store sales aggregate across 3 regions (`North`, `South`, `Central`) matching the 8 store summaries in `view_daily_sales_flash_summary_2026_08_26`.
- Exactly 12 entities exist in `franchisees`; missing franchise submissions must not be estimated or backfilled in the 16:00 cutoff run.
- Chain total spans the 26 locations tracked in `stores`; stores without an in-hand report contribute $0.00 to the 16:00 flash subtotal.