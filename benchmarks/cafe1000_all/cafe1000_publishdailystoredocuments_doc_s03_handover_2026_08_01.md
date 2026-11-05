# Store s03 Shift Handover Reference Note

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active or completed terminal assignment in `register_sessions` tied to a physical drawer. |
| Drawer Reconciliation | Cash count validation pairing `cash_drawer_counts` against `register_reconciliations`. |
| Coverage Punch | Scheduled labor window in `shift_assignments` matched to actuals in `time_punches`. |
| Beverage Modifier | Item customization recorded in `receipt_line_modifiers` applying upcharges to `receipt_lines`. |

## 2. Bespoke Metrics & Thresholds

- **Net Payment Total** = SUM(`receipt_payments.amount`) across valid receipts ($7,854.30 across 761 payments system-wide).
- **Average Ticket Value** = SUM(`receipts.total_amount`) ÷ COUNT(`receipts.receipt_id`) ($9.32 across 793 receipts).
- **Grinder Calibration Range** = Setting reading in `grinder_calibrations.setting_value` must fall between 20.0 and 35.0.
- **Tip Pool Allocation Rate** = SUM(`tip_pools.amount`) ÷ COUNT(`shift_assignments.shift_id`) ($1,253.49 recorded across 8 active pools).

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Shift Sales |
| --- | --- | --- |
| `CLOSED` | Terminal session reconciled and posted in `register_sessions` (18 sessions total). | Yes |
| `OPEN` | Active terminal session running through midday handover. | Yes |
| `VOID` | Cancelled order or item logged in `receipt_voids` (16 total records). | No |
| `REFUND` | Reversal entry in `refunds` (0 rows logged as of 15:30:00). | No |

## 4. Reporting Caveats

- State reflects operations up to simulation cut-off `2026-08-01 15:30:00` in timezone `America/Los_Angeles`.
- The `refunds` table has 0 rows; midday order cancellations exist exclusively in `receipt_voids` (16 records).
- Midday labor coverage shows 70 `shift_assignments` matching exactly 70 `time_punches` and 70 `break_records` across 112 active staff.
- External delivery volume comprises 96 `delivery_dispatches` split between 47 DoorDash orders ($400.00) and 49 Uber Eats orders ($417.25).