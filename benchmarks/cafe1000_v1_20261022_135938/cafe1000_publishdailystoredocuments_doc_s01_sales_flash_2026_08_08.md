# Store s01 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Daily Sales Flash | End-of-day revenue snapshot derived from register reconciliation and Z-reports. |
| ZREL | Zero-balanced register reconciliation release flag indicating finalized daily net sales. |
| Void Count | Frequency of cancelled line items or rejected transactions prior to payment closure. |

## 2. Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`pos_ticket_items_raw.price` − `pos_discounts_raw.amount`) for registers reconciled via `pos_z_reports` with status code `ZREL`. Store 1 flash is $1,610.35.
- **Void Count** = COUNT(`receipt_voids.void_id`) or COUNT(`pos_voids_raw.ticket_id`) per store session; flash threshold requires 0 voids for automated sign-off.
- **Register Tender Reconciliation** = SUM(`pos_s01_tenders.amount`) matched to `pos_s01_z_reports` totals across the 888 tenders and 21 Z-reports recorded.

## 3. Status Code Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `ZREL` | Reconciled register batch released to daily sales summary | Yes |
| `VOID` | Item or order voided before payment finalization (`pos_voids_raw`) | No |
| `REFUND` | Post-tender reversal transaction logged in `refunds` | No |

## 4. Daily Flash Summary Baseline

| Store ID | ZREL Net Sales ($) | Void Count |
| --- | --- | --- |
| 1 (s01) | 1610.35 | 0 |
| 2 (s02) | 1494.05 | 0 |
| 3 (s03) | 957.06 | 0 |
| 4 (s04) | 970.54 | 0 |
| 5 (s05) | 898.98 | 0 |
| 6 (s06) | 1026.01 | 0 |
| 7 (s07) | 1038.88 | 0 |
| 8 (s08) | 1108.94 | 0 |

## 5. Reporting Caveats

- Do not substitute tender amounts for net sales: `pos_s01_tenders` totals $9,163.31 across 888 transactions because tenders capture tax and tips.
- Cumulative history in `pos_s01_tickets` (918 records, $8,616.56) exceeds the single-day flash window and must not be aggregated into daily flash reports.
- All 8 stores in `view_daily_sales_flash_summary_2026_08_08` have `void_count = 0`; total system voids (122 in `receipt_voids`, 101 in `pos_voids_raw`) belong to earlier dates.
- Store 7 floating point value `1038.8799999999999` must be rounded to $1,038.88 in reporting views.