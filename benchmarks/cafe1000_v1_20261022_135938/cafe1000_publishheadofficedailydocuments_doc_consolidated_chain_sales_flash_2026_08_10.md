# Consolidated Chain Sales Flash Reference (16:00 Cutoff)

Operational state as of 2026-08-10 16:00:00 across 3 regions (North, South, Central), 20 stores, and 12 franchisees.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Company-store net sales subtotal extracted from register Z-reports (`pos_z_reports`). |
| Franchise Daily Report | Store-level daily net sales transmission recorded in `franchise_daily_sales_reports`. |
| Chain Flash Net Sales | Regional aggregation of company store ZREL sales plus timely franchise reports in hand by 16:00:00. |
| Subsequent Cycle Deferral | Franchise report received after 16:00:00; excluded from the current flash and held for the next cycle. |

## 2. Metric Formulas

- **Company ZREL Subtotal** = `SUM(pos_z_reports.net_sales)` grouped by `regions.name` ('North', 'South', 'Central') across company-operated units in `stores` (20 stores, 18 registers).
- **Franchise In-Hand Sales** = `SUM(franchise_daily_sales_reports.net_sales)` WHERE `submitted_at <= '2026-08-10 16:00:00'`.
- **Consolidated Chain Flash Sales** = Company ZREL Subtotal + Franchise In-Hand Sales.

## 3. Submission Status Encodings

| Stored value | Meaning | Counts in 16:00 Flash |
| --- | --- | --- |
| `ZREL` | Company register closed and reconciled via `pos_z_reports`. | Yes |
| `ON_TIME` | Franchise report submitted prior to 16:00:00 cutoff. | Yes |
| `LATE` | Franchise report submitted after 16:00:00; excluded from flash. | No |
| `PENDING` | Franchise report not received by 16:00:00 cutoff. | No |

## 4. Reporting Caveats

- `franchise_daily_sales_reports` contains 108 rows ($6,288.00 gross, averaging $58.22) spanning 2026-08-01 through 2026-08-09; any 2026-08-10 franchise transmissions logged after 16:00:00 must be excluded.
- Total company POS Z-reports across the network stand at 155 records totaling $67,517.74.
- All 20 stores operate within the America/Los_Angeles timezone; cutoff timestamps evaluate against local store operational time.
- Late franchise receipts never alter previously finalized flash totals; they account strictly in the subsequent reporting cycle.