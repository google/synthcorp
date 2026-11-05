# Store s06 Shift Handover Reference Note (2026-08-01 15:30:00)

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS drawer instance logged in `register_sessions` tied to terminal IDs in `registers`. |
| Drawer Reconciliation | Balancing entry in `register_reconciliations` verifying physical cash against `cash_drawer_counts`. |
| Shift Template | Standardized shift span in `shift_templates` covering store open (`05:30`) through handover (`13:00`). |
| Midday Handover | Operational transfer of register control, time punches, and logs at the 13:00 daypart change. |

## Metric Formulas and Thresholds

- **Cash Drawer Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`. Zero variance expected; values exceeding ±$5.00 require store manager sign-off.
- **Average Ticket Value** = SUM(`receipts.total_amount`) ÷ COUNT(`receipts.receipt_id`). Benchmark is $9.32 across 793 receipts ($7,389.32 total revenue).
- **Line Modifier Attach Rate** = COUNT(`receipt_line_modifiers.modifier_id`) ÷ COUNT(`receipt_lines.line_id`). Benchmark is 74.58% (1,338 modifiers on 1,794 lines totaling $1,065.90).
- **Grinder Calibration Threshold** = `grinder_calibrations.setting_value`. Operational window must remain strictly between 20.0 and 35.0.

## Shift and Transaction Encodings

| Stored value | Meaning | Counts toward sales/labor |
| --- | --- | --- |
| `05:30` | Opening shift start in `shift_templates`. | Yes |
| `13:00` | Midday shift handover in `shift_templates`. | Yes |
| `receipt_voids` | Pre-tender transaction void (16 rows recorded system-wide). | No |
| `receipt_payments` | Completed tender in `receipt_payments` (761 rows, $7,854.30 settled). | Yes |

## Reporting Caveats

- All timestamps reflect local store timezone `America/Los_Angeles`; midday shift change occurs at 13:00.
- System recorded 0 `refunds`; any voided order must be audited exclusively against `receipt_voids` (16 entries).
- Tip pool ledger reflects $1,253.49 total across 8 store pools ($156.69 store average); `tip_allocations` has 0 posted rows.
- Daily food safety logs must link 16 system `sanitation_checks` with 64 `temperature_readings` prior to register close.