# Consolidated Chain Sales Flash (16:00 Cutoff)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Chain Net Sales | Combined company-store ZREL net sales and in-hand franchise net sales submitted prior to 16:00:00. |
| ZREL | POS register end-of-day reconciliation report net subtotal for company stores. |
| Flash Cutoff | Daily 16:00:00 snapshot threshold; submissions arriving after this timestamp defer to the next cycle. |
| Late Report | Franchise daily report submitted at or after 16:00:00; excluded from the current flash. |

## 2. Metric Formulas

- **Company Net Sales**: SUM(`net_sales`) from `pos_z_reports` WHERE `report_type = 'ZREL'` grouped by region.
- **Franchise Net Sales**: SUM(`net_sales`) from `franchise_daily_sales_reports` WHERE `submitted_at < '16:00:00'` on simulation date `2026-08-02`.
- **Consolidated Chain Net Sales**: Company Net Sales + Franchise Net Sales across North, South, and Central regions.

## 3. Status Encodings

| Stored value | Meaning | Counts toward flash |
| --- | --- | --- |
| `ZREL` | Company-store register reconciliation record | Yes |
| `ON_TIME` | Franchise report submitted prior to 16:00 cutoff | Yes |
| `LATE` | Franchise report submitted at or past 16:00 cutoff | No |

## 4. Reporting Caveats

- Flash encompasses 20 stores (8 company-operated, 12 franchisee-operated) across 6 districts and 3 regions (North, South, Central).
- Franchise historical baseline holds 12 records for 2026-08-01 totaling $692.00 (average $57.67 per store report).
- Reports arriving at or past 2026-08-02 16:00:00 are flagged as late, excluded from the 16:00 subtotal, and accounted for in the subsequent cycle.
- Company-store sales require closed register `pos_z_reports`; incomplete register sessions do not post to ZREL subtotals.