# Store s04 Daily Sales Flash & Revenue Reconciliation

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Z-Report Release indicator confirming daily register close and verified net sales reconciliation. |
| Sales Flash | Daily preliminary revenue summary aggregated across stores before general ledger posting. |
| Total Void Count | Cumulative quantity of line or transaction void operations recorded during register sessions. |

## Bespoke Formulas and Thresholds

- **ZREL Net Sales** = `SUM(total_amount)` from closed register sessions matching status `ZREL` (Store s04 reads `$1,046.34`; portfolio across stores 1–8 totals `$8,811.82`).
- **Void Count** = `COUNT(void_id)` from register transaction logs for the daypart; Store s04 threshold is `0` (fleet flash reports `0` across all 8 active stores).
- **Register Discrepancy** = `actual_tender - expected_tender` derived from `register_reconciliations`; must equal `$0.00` to achieve ZREL release status.

## Status Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Z-Report Released: verified register close and settlement | Yes |
| `COMPLETED` | Fully tendered ticket without unresolved balance | Yes |
| `VOID` | Cancelled or aborted item/ticket transaction | No |

## Reporting Caveats

- Store s04 cumulative tables hold 1,265 tickets (`pos_s04_tickets` totaling $13,427.47) and 30 Z-reports (`pos_s04_z_reports`), whereas the daily flash represents a single operational cycle ($1,046.34).
- Cumulative store tenders (`pos_s04_tenders` totaling $14,182.59 across 1,203 rows) exceed ticket gross totals due to non-revenue tip allocations and fee adjustments.
- System-wide voids include 240 records in `receipt_voids` and 213 in `pos_voids_raw`, but none occurred within the s04 flash reporting window.
- Historical POS feeds operate between 2026-08-01 and 2026-08-15, with simulation cutoff at 2026-08-16 15:30:00.