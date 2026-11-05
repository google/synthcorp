# Store s07 Daily Sales Flash Reference

Operational flash metrics covering corporate stores s01–s08 across the August 1–3, 2026 reporting cycle.

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report (`pos_z_reports`) | End-of-day register reading recording gross, discounts, tenders, and final revenue reconciliation. |
| ZREL Net Sales | Net revenue recognized on terminal closeout after applying discounts and line adjustments. |
| POS Void (`pos_voids_raw`) | Cancelled line or ticket aborted prior to tender completion; tracked separately from post-tender refunds. |
| Register Reconciliation | Validation between register cash/card drawer totals and posted settlement batches. |

## Bespoke Metric Formulas & Targets

- **Store s07 Flash Net Sales**: SUM(`gross_amount` − `discount_amount`) from `pos_s07_tickets` where `status = 'ZREL'`; evaluates to $701.98 for the flash period.
- **Store s07 Ticket Items Gross**: SUM(`price`) from `pos_s07_ticket_items` totaling $1,645.50 across 387 item records (average ticket item $4.25).
- **Store s07 Tender Clearance**: SUM(`amount`) from `pos_s07_tenders` totaling $1,709.27 across 170 tender transactions (average $10.05).
- **Network Void Incident Count**: COUNT(`id`) from `receipt_voids` (46 raw events globally; 26 in `pos_voids_raw`), resolving to 0 voids during the daily flash observation window for stores 1–8.

## Status Encodings & Store Flash Totals

| Stored value | Meaning | Included in Flash | Stored Net Sales |
| --- | --- | --- | --- |
| Store 1 (`s01`) | Corporate Location 1 ZREL Sales | Yes | $1,000.70 |
| Store 2 (`s02`) | Corporate Location 2 ZREL Sales | Yes | $1,061.89 |
| Store 3 (`s03`) | Corporate Location 3 ZREL Sales | Yes | $899.69 |
| Store 4 (`s04`) | Corporate Location 4 ZREL Sales | Yes | $804.38 |
| Store 5 (`s05`) | Corporate Location 5 ZREL Sales | Yes | $771.10 |
| Store 6 (`s06`) | Corporate Location 6 ZREL Sales | Yes | $577.89 |
| Store 7 (`s07`) | Corporate Location 7 ZREL Sales | Yes | $701.98 |
| Store 8 (`s08`) | Corporate Location 8 ZREL Sales | Yes | $815.02 |

## Reporting Caveats

- `pos_s07_z_reports` contains 4 closed register batch records covering the reporting dates 2026-08-01 through 2026-08-02.
- While system-wide `receipt_voids` contains 46 void records, zero (`void_count = 0`) occurred inside the daily flash observation window for stores 1 through 8.
- Overall `receipts` table gross volume stands at $20,998.73 across 2,276 tickets, which includes digital and wholesale channels excluded from the store POS flash.
- Reconciliations must account for 2 logged POS synchronization errors (`pos_sync_errors` = 2) when matching POS extracts against general ledger journal lines.