# Store s01 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue extracted from finalized POS Z-reports (`pos_z_reports` / `pos_s01_z_reports`). |
| Daily Sales Flash | Daily snapshot across stores 1–8 (`view_daily_sales_flash_summary_YYYY_MM_DD`). |
| Void Count | Cancelled ticket item instances logged prior to payment (`receipt_voids` / `pos_voids_raw`). |
| Register Reconciliation | Session balancing comparing tenders to physical counts (`register_reconciliations`). |

## 2. Bespoke Metrics

- **Flash ZREL Net Sales** = SUM(`zrel_net_sales`); flash values are $1,674.65 (Store 1), $1,654.05 (Store 2), $942.37 (Store 3), $791.32 (Store 4), $792.51 (Store 5), $1,090.38 (Store 6), $1,023.71 (Store 7), and $996.84 (Store 8).
- **Flash Void Count** = SUM(`void_count`); evaluates to 0 across all 8 flash store records.
- **Store 1 Ticket Average** = SUM(`total`) ÷ COUNT(`ticket_id`) from `pos_s01_tickets`; yields $10.61 across 2,062 tickets totaling $21,870.57.
- **Store 1 Tender Ticket Average** = SUM(`amount`) ÷ COUNT(`tender_id`) from `pos_s01_tenders`; yields $11.66 across 1,999 records totaling $23,305.75.

## 3. Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Z-report released net revenue figure. | Yes |
| `VOID` | Cancelled order line or ticket before settlement. | No |
| `REFUND` | Settled transaction reversed to customer (32 records, $168.00). | No |

## 4. Reporting Caveats

- Store 1 daily flash net sales of $1,674.65 represents a single flash day; cumulative store activity spans 2,062 tickets across 48 Z-reports in `pos_s01_z_reports`.
- Tender gross amount in `pos_s01_tenders` ($23,305.75) exceeds ticket gross in `pos_s01_tickets` ($21,870.57) due to tip pools ($22,041.78 total across 136 records).
- All 8 store flash reporting records show an active `void_count` of 0 despite the broader network recording 255 `receipt_voids` and 223 `pos_voids_raw`.
- POS reconciliations must align with `register_reconciliations` (306 rows between 2026-08-01 and 2026-08-17).