# Shift Handover Note — 2026-08-05 15:30:00

Business date `2026-08-05` summary across 2 registers (cumulative window `2026-08-01` to `2026-08-05`: 10 `register_sessions`, 1,145 `receipts` totaling $14,277.74, 17 `receipt_voids`, 1 `refunds` row at $3.00).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Single drawer shift in `register_sessions` (`opened_at` to `closed_at`), linked to `cash_drawer_counts` and `register_reconciliations`. |
| Expected Cash | System-calculated drawer balance (`cash_expected`) from opening float plus net cash payments. |
| Counted Cash | Physical tender verified at close (`cash_counted`). |
| ZREL Receipt | Released, settled POS transaction included in daily sales. |
| ZVOID Receipt | Voided POS transaction logged in `receipt_voids` and excluded from revenue. |

## 2. Metrics & Formulas

- **Drawer Over/Short** = `cash_counted` - `cash_expected`. For `2026-08-05`, total variance across both registers is +$2.00 (+$1.00 per register).
- **Daily Gross Revenue** = `zrel_net_sales` ($2,617.99) + `zrel_tax_amount` ($222.65) = `zrel_total_amount` ($2,840.64) across 205 `zrel_receipt_count` tickets.
- **Average ZREL Ticket (2026-08-05)** = `zrel_total_amount` ÷ `zrel_receipt_count` = $13.86 (vs. 5-day `receipts` average of $12.47 across 1,145 tickets).

## 3. Status & Category Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Released sales receipt (`zrel_receipt_count` = 205 on `2026-08-05`). | Yes |
| `ZVOID` | Voided receipt (`zvoid_receipt_count` = 1 on `2026-08-05`; 17 cumulative rows in `receipt_voids`). | No |

## 4. Register Session Reconciliations (2026-08-05)

| `register_id` | `opened_by_employee_id` | `opened_at` | `closed_at` | `cash_expected` | `cash_counted` | `over_short` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 6 | 2026-08-05 05:30:00 | 2026-08-05 14:00:00 | $175.72 | $176.72 | $1.00 |
| 2 | 13 | 2026-08-05 05:30:00 | 2026-08-05 14:00:00 | $195.56 | $196.56 | $1.00 |

## 5. Operational Handover & Reporting Caveats

- **Opening Crew Handover**: Both registers closed at `14:00:00` with a $1.00 overage each. Verify morning floats against `shift_templates` (`05:30` and `06:00` start times), check 1 open work order in `maintenance_work_orders`, and keep `grinder_calibrations` within the `26.0`–`30.0` window.
- **Void Exclusion**: The 1 `ZVOID` ticket (`void_count` = 1) on `2026-08-05` is excluded from `zrel_net_sales` ($2,617.99) and `zrel_total_amount` ($2,840.64).
- **Payment Settlement Lag**: `receipt_payments` (1,095 rows, $15,306.89) and `bank_transactions` (window `2026-08-02` to `2026-08-06`, $12,053.44) include gift card reloads (`gift_card_transactions`: 127 rows, $3,345.67) and next-day settlements, so they do not equal `receipts` revenue ($14,277.74).