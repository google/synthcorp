# Store Daily Sales Flash: Store s04 Reference

Operational reference for daily revenue flash reporting, ZREL net sales, and void reconciliations across POS and store marts.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL | SAP-standard net revenue release status applied to settled sales tickets. |
| Flash Sales | Preliminary daily gross-to-net operational sales reported prior to ledger close. |
| Line Void | Item removed prior to POS ticket completion; tracked in `receipt_voids` (255 rows). |
| Comp Ratio | Discretionary discount and promotional concession base evaluated per shift. |

## 2. Metric Formulas & Operational Totals

- **ZREL Net Sales** = SUM(`receipts.total_amount`) WHERE status release is active (`ZREL`). Store s04 flash total is $791.32.
- **Void Count** = COUNT(`receipt_voids.void_id`) or SUM(`pos_voids_raw.void_id`); reports 0 active voids during the flash window for store 4.
- **Store Flash Net Sales Benchmark (8-Store Portfolio)**:
  - Store 1: $1,674.65 (0 voids)
  - Store 2: $1,654.05 (0 voids)
  - Store 3: $942.37 (0 voids)
  - Store 4 (s04): $791.32 (0 voids)
  - Store 5: $792.51 (0 voids)
  - Store 6: $1,090.38 (0 voids)
  - Store 7: $1,023.71 (0 voids)
  - Store 8: $996.84 (0 voids)
- **POS Store s04 Raw Scope**: `pos_s04_tickets` has 1,356 tickets ($14,487.31 total), 3,323 ticket items ($14,914.40), and 1,292 tender records ($15,317.81) across 32 Z-reports.

## 3. Status Encodings

| Stored Value | Meaning | Counts in ZREL Net Sales |
| --- | --- | --- |
| `ZREL` | Released standard sale finalized on register session | Yes |
| `VOID` | Cancelled pre-tender transaction line | No |
| `REFUND` | Settled return reversal; 32 refunds recorded ($168.00 total) | No |
| `COMP` | 100% promotional concession or service recovery item | No |

## 4. Reporting Caveats

- `pos_s04_z_reports` contains 32 Z-reports spanning 2026-08-01 through 2026-08-16; flash cuts at mid-month reconciliation.
- Store s04 tender gross ($15,317.81) exceeds ticket subtotal ($14,487.31) due to card settlement processing tips and sales tax.
- Daily flash views `view_daily_sales_flash_summary_2026_08_01` through `2026_08_17` report exactly 8 store rows per daily run.
- Zero voids are captured in the snapshot flash array despite 255 system-wide `receipt_voids` across the general register ledger.