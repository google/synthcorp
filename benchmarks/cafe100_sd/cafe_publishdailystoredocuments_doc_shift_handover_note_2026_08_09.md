# Shift Handover Note — 2026-08-09 15:30:00

Business date `2026-08-09` close summary across 2 `registers` (18 cumulative `register_sessions` and `register_reconciliations` from `2026-08-01` to `2026-08-09`; 2,056 total `receipts` generating $25,914.38 gross revenue).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active drawer window in `register_sessions` (`opened_at` to `closed_at`). Both registers ran `05:30:00` to `14:00:00` on `2026-08-09`. |
| Expected Cash | System-calculated drawer balance (`cash_expected`) in `register_reconciliations`. |
| Counted Cash | Physical drawer tender (`cash_counted`) logged in `cash_drawer_counts` at session close. |
| Voided Receipt | Cancelled ticket tracked in `receipt_voids` (38 cumulative rows; 4 on `2026-08-09`). |

## 2. Metrics & Reconciliations (2026-08-09)

- **Drawer Over/Short** = `cash_counted` − `cash_expected`. Net store variance on `2026-08-09` is +$1.50 across both registers.
- **Register 1 (`register_id = 1`)**: Opened by `opened_by_employee_id = 13` (`05:30:00`–`14:00:00`). `cash_expected` = $176.09, `cash_counted` = $175.59, `over_short` = -$0.50.
- **Register 2 (`register_id = 2`)**: Opened by `opened_by_employee_id = 6` (`05:30:00`–`14:00:00`). `cash_expected` = $203.17, `cash_counted` = $205.17, `over_short` = +$2.00.
- **Daily Gross Total (`zrel_total_amount`)** = `zrel_net_sales` ($2,646.85) + `zrel_tax_amount` ($225.01) = $2,871.86 across 202 released receipts.

## 3. Receipt Status Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `ZREL` | Released and finalized receipt (`zrel_receipt_count` = 202 on `2026-08-09`). | Yes |
| `ZVOID` | Voided receipt (`zvoid_receipt_count` = 4, matching `void_count` = 4 on `2026-08-09`). | No |

## 4. Next-Day Opening Crew Handover

- **Shift Templates**: Opening shifts start at `05:30` and `06:00` (`shift_templates`). Verify `time_off_requests` (4 rows through `2026-08-09`).
- **Equipment & Calibration**: Dial in grinders within the historical `grinder_calibrations` window (`26.0` to `30.0` across 20 records) and review the 3 open `maintenance_work_orders`.
- **Roasting & QC**: Fresh `roast_batches` (3 rows) and `cupping_sessions` (3 rows) were logged on `2026-08-09` from the 4 `green_coffee_lots`.

## 5. Reporting Caveats

- Daily audit views switched naming conventions on `2026-08-08` from `v_*_view_YYYY_MM_DD` (e.g., `v_void_count_view_2026_08_07`) to `view_*_YYYY_MM_DD` (e.g., `view_zvoid_count_2026_08_09`).
- `bank_transactions` (10 rows, $29,351.95) extend to `2026-08-10`, whereas `card_settlements` (9 rows, $581.91) and `tip_pools` (9 rows, $3,500.22) close on `2026-08-09`.
- `refunds` (2 rows, $12.00 total) are tracked separately from `receipt_voids` (38 rows).