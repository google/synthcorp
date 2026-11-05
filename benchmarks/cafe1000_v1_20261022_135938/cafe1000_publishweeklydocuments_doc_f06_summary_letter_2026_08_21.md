# Franchisee Weekly Pack Summary: Franchisee f06

Operational reference for franchisee `f06` settlement, sales compliance, and inventory packs through week ending 2026-08-21 18:00:00 (system timestamp: 2026-08-21 17:00:00).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Weekly consolidated report in `fr_f06_weekly_pack` summarizing daily revenue, labor, and stock. |
| Royalty Base | Net sales qualifying for royalty assessment under the 2026-01-15 franchise agreement. |
| Daily Sales Report | Per-day store submission recorded in `fr_f06_daily_sales` (network aggregated in `franchise_daily_sales_reports`). |
| Inventory Variance | Discrepancy between theoretical usage and physical counts in `fr_f06_daily_inventory`. |

## 2. Metric Formulas and Thresholds

- **Net Sales** = SUM(`gross_sales` − `discounts` − `refunds`) from `fr_f06_daily_sales`. Franchisee `f06` accumulated $1,156.00 across 20 reported days (2026-08-01 to 2026-08-20; network average ticket $57.80 vs. network-wide $58.23 across 240 reports).
- **Royalty Assessment** = Royalty Base × fee percentage schedule from `franchise_agreements` (network royalty total $188,220.00 across 36 summary lines in `franchise_royalty_summary`).
- **Receipt Count** = COUNT(`receipt_id`) from daily register submissions; must match POS tender transaction counts.
- **Inventory On Hand** = SUM(`closing_quantity`) in `fr_f06_daily_inventory` across 120 item-day records.

## 3. Status Encodings

| Stored value | Meaning | Royalty Base |
| --- | --- | --- |
| `POSTED` | Confirmed daily register close; included in weekly settlement. | Included |
| `ADJUSTED` | Reconciliation adjustment applied for card/cash drift. | Included |
| `PENDING` | Sales report drafted but unverified at 17:00:00 simulation cutoff. | Excluded |
| `VOID` | Voided transaction or cancellation record. | Excluded |

## 4. Reporting Caveats

- `fr_f06_daily_sales` covers 20 records through 2026-08-20; the closing cycle for 2026-08-21 18:00:00 remains open at the 17:00:00 simulation timestamp.
- Exactly 3 weekly pack records exist in `fr_f06_weekly_pack` for August 2026.
- Franchisee agreement contracts for all 12 operators originated on 2026-01-15; no mid-term rate amendments exist.
- Stock positions rely on 120 rows in `fr_f06_daily_inventory`; counts after 2026-08-20 require the next scheduled physical audit.