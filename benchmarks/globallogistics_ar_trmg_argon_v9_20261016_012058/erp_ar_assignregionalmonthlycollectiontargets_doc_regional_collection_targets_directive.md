# Group Treasury Regional Monthly Cash Collection Targets Directive

Simulation state at `2026-08-01 06:00:00`: 50 rows in `tabCustomer`, 450 rows in `tabSales_Invoice` (`2026-04-03` to `2026-07-31`), and 5 rows in `tabRegional_Collection_Target` for `target_month = '2026-08'`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Target Grain | One row per `sales_region` × `target_month` (`YYYY-MM`) in `tabRegional_Collection_Target`. |
| `opening_receivables_eur` | Regional starting AR balance in EUR at the beginning of `target_month`. |
| `collection_target_eur` | Monthly cash receipt target in EUR for the `sales_region`. |
| `dso_target_days` | Target Days Sales Outstanding threshold (45.0 days across all regions). |

## 2. Metrics & Sizing Rules

- **Target Sizing Rule**: `collection_target_eur` = ROUND(0.85 × `opening_receivables_eur`, 2); `dso_target_days` = 45.0.
- **Regional Collection Attainment**: `SUM(receipts for the region's customers in the month) / collection_target_eur`, computed only after pre-aggregating receipt rows to `tabCustomer.sales_region` × `strftime('%Y-%m', booking_date)`.

## 3. Regional Target Encodings (2026-08)

| `target_id` | Stored `sales_region` | `target_month` | `opening_receivables_eur` | `collection_target_eur` | `dso_target_days` | Counts in KPI |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `Asia-Pacific` | `2026-08` | 927140.30 | 788069.26 | 45.0 | Yes |
| 2 | `DACH` | `2026-08` | 1452183.18 | 1234355.70 | 45.0 | Yes |
| 3 | `France & Benelux` | `2026-08` | 1327962.06 | 1128767.75 | 45.0 | Yes |
| 4 | `Americas` | `2026-08` | 1073152.12 | 912179.30 | 45.0 | Yes |
| 5 | `Rest of Europe` | `2026-08` | 1077803.24 | 916132.75 | 45.0 | Yes |

## 4. Reporting Caveats

- **Fan-Out Trap**: Never join `tabRegional_Collection_Target` directly to `tabCustomer`, `tabPayment_Entry`, or `tabBank_Transaction` before aggregating; doing so repeats `collection_target_eur` and `opening_receivables_eur` once per customer or payment row.
- **Aggregation Pattern**: Group receipt transactions by `tabCustomer.sales_region` and `strftime('%Y-%m', booking_date)` in a CTE or subquery first, then join to `tabRegional_Collection_Target` on `sales_region` and `target_month`.
- **Zero-Receipt State**: At `2026-08-01 06:00:00`, `tabPayment_Entry` and `tabBank_Transaction` contain 0 rows; use `LEFT JOIN` from `tabRegional_Collection_Target` and `COALESCE(SUM(...), 0)` so all 5 regions return 0.00% attainment rather than dropping out.