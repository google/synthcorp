# Store s04 Shift Handover Reference Note

Operational handover guide for store `s04` covering register sessions, register status, staffing, and midday operational metrics as of 2026-08-18 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | An active POS terminal assignment window tracked in `register_sessions` (324 enterprise-wide rows) and closed via `cash_drawer_counts` and `register_reconciliations`. |
| Midday Handover | Transition between opening template `05:30` and closing shift template `13:00` logged in `shift_templates`. |
| Z-Report | Final end-of-session POS terminal balancing record in `pos_s04_z_reports` (34 rows through 2026-08-17). |
| Comp Ratio | Value of comps relative to shift sales, tracked in `rpt_shift_comp_ratio_daily` ($2,127.56 across 88 daily records). |

## 2. Bespoke Metrics & Thresholds

- **Midday Revenue Coverage**: SUM(`pos_s04_tickets.total_amount`) across completed sessions. Store `s04` lifetime ticket volume is 1,434 tickets for $15,318.95 gross (average ticket $10.68).
- **Modifier Margin Addition**: SUM(`receipt_line_modifiers.modifier_price`) reading `receipt_line_modifiers` (25,007 rows totaling $18,228.15; average $0.73/item).
- **Cash Variance Threshold**: Calculated as `reconciled_amount` - `counted_amount` via `int_cash_variances` (180 total records totaling -$21.00; variance alert if negative).
- **Store Hourly Labor Target**: Handover staffing ratio verified against `int_labor_hours` (72 records totaling 4,537.00 hours) and `int_labor_cost` ($89,652.00 across 80 rows).

## 3. Register & Shift Status Codes

| Stored Value | Meaning | Handover Reconciled |
| --- | --- | --- |
| `OPEN` | Active register session accepting orders | No |
| `RECONCILED` | Balanced drawer count matching register reconciliation | Yes |
| `OVER_SHORT` | Drawer imbalance flagged in `int_cash_variances` | Requires Mgr Signoff |
| `VOID_APPROVED` | Shift void logged in `receipt_voids` (270 enterprise rows) | Yes |

## 4. Reporting Caveats

- Store `s04` register exports in `pos_s04_tickets` reflect 1,434 tickets and 1,367 tenders totaling $16,176.39; discrepancies between ticket and tender revenue stem from unclosed or multi-tender receipts.
- Live midday simulation window on 2026-08-18 contains unfinalized register sessions; official Z-reports in `pos_s04_z_reports` cover up to 2026-08-17 only.
- DoorDash and UberEats deliveries (1,036 and 952 total orders respectively) bypass physical store drawers and reconcile directly via external delivery files.