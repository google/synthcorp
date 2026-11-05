# Shift Handover Note — 2026-08-08 15:30:00

Business date `2026-08-08`. Summarizes 2 daily register sessions across 2 active `registers` (16 total `register_sessions` and `register_reconciliations` from `2026-08-01` to `2026-08-08`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Single drawer shift in `register_sessions` (`opened_at` `05:30:00` to `closed_at` `14:00:00` on `2026-08-08`). |
| Drawer Reconciliation | Audit in `register_reconciliations` and `cash_drawer_counts` comparing physical cash to expected system cash. |
| ZREL Receipt | Released, valid sales transaction in `receipts` (`zrel_receipt_count` = 231 on `2026-08-08`). |
| ZVOID Receipt | Voided transaction recorded in `receipts` and `receipt_voids` (`zvoid_receipt_count` = 5 on `2026-08-08`; 34 cumulative rows). |

## 2. Metrics & Register Reconciliations

- **Drawer Over/Short** = `cash_counted` − `cash_expected`. Net variance across both registers on `2026-08-08` is `0.00`.
- **Daily ZREL Gross Total** = `zrel_net_sales` (`3168.54`) + `zrel_tax_amount` (`269.39`) = `zrel_total_amount` (`3437.93`).
- **Cumulative Store Volume** = 1,842 `receipts` ($23,201.13 gross, $12.60 avg) and 1,753 `receipt_payments` ($24,744.07 gross) across `2026-08-01`..`2026-08-08`.

| `register_id` | `opened_by_employee_id` | `opened_at` | `closed_at` | `cash_expected` | `cash_counted` | `over_short` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 13 | `2026-08-08 05:30:00` | `2026-08-08 14:00:00` | 237.65 | 236.65 | -1.00 |
| 2 | 6 | `2026-08-08 05:30:00` | `2026-08-08 14:00:00` | 274.76 | 275.76 | 1.00 |

## 3. Transaction Encodings (`2026-08-08`)

| Stored Value / Metric | Meaning | `2026-08-08` Value | Counts Toward Net Sales |
| --- | --- | --- | --- |
| `ZREL` (`zrel_receipt_count`) | Completed sales receipts | 231 | Yes (`zrel_net_sales` = $3,168.54) |
| `ZVOID` (`zvoid_receipt_count`) | Cancelled receipts (`void_count` = 5) | 5 | No |

## 4. Reporting Caveats & Opening Handover

- **Offsetting Variances**: Register 1 (`-1.00`) and Register 2 (`+1.00`) reflect a $1.00 bill misplaced between drawers during peak; keep cash trays strictly separated at `05:30` open.
- **Line & Modifier Granularity**: The 1,842 cumulative `receipts` comprise 3,721 `receipt_lines` ($15,960.10) and 3,047 `receipt_line_modifiers` ($1,735.00). Do not sum `receipt_lines` alone for top-line revenue.
- **Refunds vs. Voids**: Only 1 row exists in `refunds` ($3.00 total) vs. 34 in `receipt_voids`; pre-settlement cancellations post as `ZVOID` rather than `refunds`.
- **Opening Checks**: Verify `grinder_calibrations` (window `26.0`..`30.0`, 16 rows) and `sanitation_checks` (16 rows) before `05:30` shift templates begin.