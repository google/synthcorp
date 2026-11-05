# Opening and Closing Checklist — 2026-08-01 15:30:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | One `register_sessions` row per active terminal (`registers`: 2 rows) spanning `opened_at` (`2026-08-01 05:30:00`) to `closed_at` (`2026-08-01 14:00:00`). |
| Cash Reconciliation | Pairing of `cash_drawer_counts` (2 rows) and `register_reconciliations` (2 rows) for `business_date` `2026-08-01`. |
| Cold-Holding Log | Post-close temperature verification in `temperature_readings` (8 rows across 4 cooling units out of 15 total `equipment` rows). |
| Station Sign-Off | Store-wide hygiene audit stored in `sanitation_checks` (2 rows for `2026-08-01`). |

## 2. Metrics & Formulas

- **Drawer Over/Short** = `cash_counted - cash_expected`. On `2026-08-01`, `register_id = 1` (`opened_by_employee_id = 6`) logged `428.26 - 427.76 = 0.5`, and `register_id = 2` (`opened_by_employee_id = 13`) logged `103.85 - 103.35 = 0.5`.
- **Total Counted Cash** = `SUM(cash_counted)` across all reconciled sessions (`532.11` vs `531.11` expected; net variance `1.00`).
- **Cooling Compliance Rate** = `SUM(within_range) / COUNT(reading_id)` in `temperature_readings`. On `2026-08-01`, 8 of 8 readings between `14:01:29` and `14:53:47` scored `within_range = 1` (`36.0`°F to `39.0`°F).
- **Sanitation Pass Count** = `passed_sanitation_checks` (`2` passed, `0` `failed_sanitation_checks`).

## 3. Equipment & Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `within_range = 1` | Temperature between `36.0`°F and `39.0`°F (8 readings). | Yes |
| `equipment_id = 7` | `Under-Counter Refrigerator 1` (`reading_id` 2, 8: `37.5`°F, `38.0`°F). | Yes |
| `equipment_id = 8` | `Under-Counter Refrigerator 2` (`reading_id` 6, 7: `36.5`°F, `36.0`°F). | Yes |
| `equipment_id = 9` | `Pastry Display Case` (`reading_id` 3, 4: `39.0`°F, `36.0`°F). | Yes |
| `equipment_id = 10` | `Walk-in Refrigerator` (`reading_id` 1, 5: `37.0`°F, `38.0`°F). | Yes |

## 4. Reporting Caveats

- Each monitored cooling unit (`equipment_id` 7, 8, 9, 10) records exactly 2 `temperature_readings` rows during closing (`14:01:29` to `14:53:47`); deduplicate by `equipment_id` when counting distinct units.
- `passed_sanitation_checks` (`2`) and `failed_sanitation_checks` (`0`) are store-wide totals from `sanitation_checks` (2 rows); joining them directly to `temperature_readings` repeats the count across all 8 rows.
- `cash_expected` (`531.11` total) reflects cash tenders only; total store volume is 237 `receipts` (`$3,090.70`) and 223 `receipt_payments` (`$3,259.58`), with 7 `receipt_voids` and 0 `refunds`.