# Franchisee f06 Weekly Pack Summary — Week Ending 2026-08-07

## Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Weekly reporting roll-up recorded in `fr_f06_weekly_pack` (1 row) covering sales, labor, and inventory through 2026-08-06. |
| Daily Sales Report | Daily POS register submission in `fr_f06_daily_sales` (6 rows, $352.00 total gross revenue). |
| Royalty Base | Net sales sum reported in `franchise_daily_sales_reports` subject to royalty calculation. |
| Inventory on Hand | Daily SKU inventory tracking recorded in `fr_f06_daily_inventory` (36 rows over 6 operating days). |

## Metric Formulas

- **Weekly Net Sales** = SUM(`gross_amount`) in `fr_f06_daily_sales`; evaluates to $352.00 across 6 days with an average daily ticket of $58.67.
- **Royalty Assessment Base** = Net sales validated against `franchise_agreements` (dated 2026-01-15); franchisee f06 contributes to the 12-franchisee `franchise_royalty_summary` total of $61,440.00 (average $5,120.00).
- **Daily Report Count** = COUNT(`report_id`) in `fr_f06_daily_sales`; 6 daily transaction records submitted out of 72 total system records ($4,096.00 total across all 12 franchisees).
- **Weekly Stock Count Entries** = COUNT(`inventory_line_id`) in `fr_f06_daily_inventory`; exactly 36 daily tracking snapshots across the 6-day reporting cycle.

## Status Encodings

| Stored value | Meaning | Included in settlement |
| --- | --- | --- |
| `CLOSED` | Finalized daily sales in `fr_f06_daily_sales` (6 records, 2026-08-01 to 2026-08-06). | Yes |
| `GENERATED` | Generated pack record in `fr_f06_weekly_pack` (1 record). | Yes |
| `PENDING` | Incomplete reporting interval ending 2026-08-07 18:00:00 prior to Friday close. | No |

## Reporting Caveats

- Operating records for franchisee f06 cover 2026-08-01 through 2026-08-06; 2026-08-07 remains unclosed at simulation timestamp 2026-08-07 17:00:00.
- Network daily sales in `franchise_daily_sales_reports` total $4,096.00 across 72 records, with franchisee f06 representing $352.00.
- Franchise agreements across all 12 franchisees share an effective commencement date of 2026-01-15.