# Shift Handover Note — 2026-08-12 15:30:00

Business date `2026-08-12` (window `2026-08-01` to `2026-08-12`): 24 cumulative `register_sessions` across 2 `registers`, 2,752 total `receipts` ($34,494.43 gross, $12.53 average ticket).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | One row in `register_sessions` paired 1:1 with `cash_drawer_counts` and `register_reconciliations` (24 rows each). |
| Over/Short | Cash variance stored in `register_reconciliations.over_short` comparing counted drawer cash to expected cash. |
| ZREL Receipt | Released, valid sales receipt (`zrel_receipt_count`: 223 on `2026-08-12`). |
| ZVOID Receipt | Voided receipt excluded from net sales (`zvoid_receipt_count`: 5 on `2026-08-12`; 52 cumulative rows in `receipt_voids`). |

## 2. Metrics & Formulas

- **Over/Short Variance** = `cash_counted - cash_expected` (stored as `over_short`). On `2026-08-12`, Register 1 recorded `150.64 - 153.64 = -3.0` and Register 2 recorded `195.04 - 196.54 = -1.5` (combined shift variance: `-$4.50`).
- **Daily Gross Receipts** = `zrel_net_sales + zrel_tax_amount = zrel_total_amount`. For `2026-08-12`, `$2,799.31 + $237.93 = $3,037.24` across 223 `ZREL` receipts.
- **Line Item & Modifier Revenue** = Cumulative `receipt_lines` (5,412 rows, $23,604.10) plus `receipt_line_modifiers` (5,377 rows, $2,815.05).

## 3. Register Session & Receipt Encodings (2026-08-12)

| Stored Value / Entity | Meaning & Shift Details (05:30:00–14:00:00) | Counts Toward Sales |
| --- | --- | --- |
| `register_id = 1` | Opened by `opened_by_employee_id = 13`. Expected: $153.64, Counted: $150.64, `over_short`: -$3.00. | Yes |
| `register_id = 2` | Opened by `opened_by_employee_id = 6`. Expected: $196.54, Counted: $195.04, `over_short`: -$1.50. | Yes |
| `ZREL` | Released transaction flow (`zrel_receipt_count` = 223; `zrel_net_sales` = $2,799.31). | Yes |
| `ZVOID` | Voided receipt (`zvoid_receipt_count` = 5, `void_count` = 5). | No |

## 4. Operational Caveats & Opening Crew Handover

- **Opening Shift Schedule**: Next day's opening crew must adhere to `shift_templates` start times between `05:30` and `06:00` and verify starting drawer floats after today's `-$4.50` combined `over_short`.
- **Equipment & Calibration**: Verify `grinder_calibrations` remain within the `26.0` to `30.0` operational window (26 cumulative records) and check the 3 open `maintenance_work_orders` and 3 `inspection_findings` from `2026-08-11`.
- **Payment vs. Receipt Totals**: Cumulative `receipt_payments` (2,620 rows, $36,762.57) exceed `receipts` ($34,494.43) due to tip flows (`tip_pools`: 12 rows, $4,596.21) and `gift_card_transactions` (228 rows, $5,148.96).
- **Daily Audit Views**: Reconcile `2026-08-12` activity using `view_zvoid_count_2026_08_12` and `view_member_zrel_count_2026_08_12` (replacing the `v_*_view_YYYY_MM_DD` naming convention used `2026-08-01` through `2026-08-07`).