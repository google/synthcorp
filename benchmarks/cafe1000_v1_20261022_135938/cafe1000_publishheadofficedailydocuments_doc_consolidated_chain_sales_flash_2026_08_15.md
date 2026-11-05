# Consolidated Chain Sales Flash Reference (2026-08-15 16:00:00)

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Company-store net sales subtotal extracted from reconciled POS register Z-reports. |
| Flash Sales | Consolidated chain sales aggregated at the 16:00 cutoff across company and franchise units. |
| Cutoff Window | Operational deadline at 16:00:00; determines inclusion in that day's flash reporting cycle. |
| Late Report | Any franchise submission received past 16:00:00; excluded from the flash and rolled over. |

## Bespoke Metric Formulas

- **Company Store Net Sales** = SUM(`net_amount`) from register Z-reports filtered by region IN ('North', 'South', 'Central') and status = 'ZREL'.
- **Franchise Flash Net Sales** = SUM(`net_sales`) from `franchise_daily_sales_reports` where `submission_time` <= '2026-08-15 16:00:00'.
- **Chain Net Sales** = Company Store Net Sales + Franchise Flash Net Sales for records in hand by 16:00:00.
- **Franchise Filing Cutoff** = Submission timestamp threshold of 16:00:00; records where `submission_time` > '16:00:00' evaluate to 0 in that day's flash.

## Status Encodings

| Stored Value | Meaning | Counts Toward Flash |
| --- | --- | --- |
| `ZREL` | Company-store register closed, reconciled daily sales total | Yes |
| `SUBMITTED` | Franchise daily sales report received prior to 16:00:00 cutoff | Yes |
| `LATE` | Franchise report arriving past 16:00:00 cutoff; held for next cycle | No |
| `VOID` | Voided POS ticket; excluded from gross-to-net calculations | No |

## Reporting Caveats

- Franchise reports submitted past 16:00:00 are flagged as late, excluded from the 2026-08-15 flash subtotal, and accounted for in the subsequent cycle.
- Prior ground-truth `franchise_daily_sales_reports` contains 168 rows totaling $9,764.00 spanning 2026-08-01 through 2026-08-14 across 12 franchisees.
- Company-store subtotals aggregate across 3 regions (North, South, Central) matching 8 company units in `view_daily_sales_flash_summary_2026_08_15`.
- Register reconciliations exclude refunds (24 rows, $104.00) and voided tickets (225 rows in `receipt_voids`) from net sales.