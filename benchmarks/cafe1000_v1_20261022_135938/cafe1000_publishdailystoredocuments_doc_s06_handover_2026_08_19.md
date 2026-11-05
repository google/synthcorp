# Store s06 Shift Handover Note

Midday operational status for store s06 as of 2026-08-19 15:30:00 across active register sessions, staffing coverage, and terminal reconciliations.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS shift tracked in `register_sessions` (342 total network rows across 18 registers). |
| Midday Handover | Operational transition window between morning (05:30) and midday/closing shifts (up to 13:00 template start). |
| Z-Report | Final end-of-shift register reconciliation report (`pos_s06_z_reports` has 36 rows; network `pos_z_reports` has 306). |
| Cash Drawer Count | Midday physical count stored in `cash_drawer_counts` (342 records network-wide). |

## Bespoke Formulas & Thresholds

- **Store Gross Ticket Total**: SUM(`gross_amount`) from `pos_s06_tickets` = $16,577.62 across 1,531 tickets (average ticket $10.83).
- **Store Item Revenue**: SUM(`line_total`) from `pos_s06_ticket_items` = $17,064.40 across 3,776 lines (average $4.52/item).
- **Store Tender Collected**: SUM(`amount`) from `pos_s06_tenders` = $17,615.77 across 1,478 records (average $11.92/tender).
- **Network Cash Variance Tolerance**: Flag register shift if ABS(`variance_amount`) > $0.00 (`int_cash_variances` logged 198 rows totaling -$23.00, average -$0.12).
- **Comp Ratio Ceiling**: Total shift comps must not exceed 2.0% of gross sales (`rpt_shift_comp_ratio_daily` tracks 96 records totaling $2,328.50).

## Status Encodings

| Stored Value | Meaning | Counts as Active Session |
| --- | --- | --- |
| `OPEN` | Active register session currently accepting tenders | Yes |
| `RECONCILED` | Balanced drawer count matching `register_reconciliations` | No |
| `SYNC_ERROR` | Terminal offline / packet drop (`pos_sync_errors` logged 8 rows) | No |
| `ZREL` | Standard operational loyalty/tender release status code | Yes |

## Reporting Caveats

- Store s06 POS ticket logs (`pos_s06_tickets`) span 2026-08-01 through 2026-08-18; live transactions on 2026-08-19 remain in `register_sessions` and `cash_drawer_counts` until batch export.
- Network-wide void logs record 286 receipt voids in `receipt_voids` ($1,589.50 in `rpt_void_rate_daily`), which must be excluded from net drawer sales.
- Staff coverage across store rosters is governed by 1,164 `shift_assignments` and 1,164 matched `time_punches` with 0 unresolved open punches.