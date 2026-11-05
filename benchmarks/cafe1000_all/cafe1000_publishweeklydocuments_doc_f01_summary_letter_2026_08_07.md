# Franchisee f01 Weekly Pack & Settlement Reference

Operational window 2026-08-01 to 2026-08-06 for week ending 2026-08-07 18:00:00; franchisee `f01` logged 6 daily sales rows ($332.00 total, $55.33 average ticket), 36 inventory rows, and 1 weekly pack record.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Franchisee summary table `fr_f01_weekly_pack` compiling weekly net sales, labor, inventory, and settlement. |
| Royalty Base | Net sales total reported across `fr_f01_daily_sales` over the 6 active reporting dates (2026-08-01 to 2026-08-06). |
| Inventory on Hand | Daily item counts tracked across 36 rows in `fr_f01_daily_inventory`. |
| Settlement Summary | Net franchise dues compiled for franchisor settlement prior to electronic transfer. |

## 2. Bespoke Metric Formulas

- **Weekly Net Sales** = SUM(`gross_amount`) across all 6 rows in `fr_f01_daily_sales` for 2026-08-01 through 2026-08-06; equals $332.00.
- **Average Daily Sales Ticket** = SUM(`gross_amount`) ÷ COUNT(`records`) from `fr_f01_daily_sales`; benchmark threshold is $55.33.
- **Royalty Assessment Base** = SUM(`net_sales`) from `fr_f01_daily_sales`, applying fee rules established in `franchise_agreements` (12 agreements dated 2026-01-15).
- **Ending Inventory Balance** = SUM(`quantity_on_hand`) from `fr_f01_daily_inventory` across 36 daily tracking entries ending 2026-08-06.

## 3. Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `DRAFT` | Initial pack compiled prior to weekly cut-off; pending review. | No |
| `POSTED` | Reconciled daily sales batch from `fr_f01_daily_sales` (6 records). | Yes |
| `FINAL` | Closed weekly pack row ready for franchisor remittance. | Yes |
| `HELD` | Audit hold for inventory variance or discrepancy; excludes dues transfer. | No |

## 4. Reporting Caveats

- `fr_f01_daily_sales` covers only 6 reporting dates (2026-08-01 to 2026-08-06); 2026-08-07 has 0 daily records posted prior to the 17:00:00 simulation timestamp.
- System-wide `franchise_weekly_packs` contains 0 rows; summary reporting relies strictly on franchisee table `fr_f01_weekly_pack` (1 row).
- Global table `franchise_royalty_summary` contains 12 rows totaling $61,440.00 ($5,120.00 average ticket) and reflects agreement-level terms, not intra-week flash numbers.
- `view_food_safety_log_summary_2026_08_07` contains 0 rows on the week ending date.