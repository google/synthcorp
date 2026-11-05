# Store Task and Audit Standards

Standards for operational checklists, morning dial-in audits, register drawer counts, and unannounced district manager reviews across 20 store locations.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Morning Dial-In | Pre-opening verification of grinder calibrations and brew equipment (120 active equipment units). |
| Cash Drawer Count | Physical count of drawer currency against the POS session float across 18 store registers. |
| Task Template | Predefined operational checklist definition; 12 standard templates configured in `store_task_templates`. |
| DM Quality Review | Unannounced quality and cleanliness audit conducted by District Managers across 6 districts. |

## 2. Metric Formulas and Thresholds

- **Cash Count Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`. Tolerable variance threshold is $\pm\$5.00$; deviations exceeding this trigger manager escalation.
- **Task Completion Rate** = `COUNT(store_task_completions.task_id)` ÷ `COUNT(store_tasks.id)`. Daily target is 1.00 (100%) completed prior to shift template end.
- **Dial-In Variance Score** = ABS(`grinder_calibrations.actual_yield_grams` − `recipe_components.target_yield_grams`). Target threshold is $\le 0.5\text{g}$ variance per espresso recipe.
- **DM Audit Score** = SUM(`store_audit_items.score`) ÷ SUM(`store_audit_items.max_score`) $\times 100$. Minimum passing standard is 85.0%.

## 3. Status Encodings

| Stored value | Meaning | Included in SLA compliance |
| --- | --- | --- |
| `COMPLETED` | Task or audit executed and verified within window | Yes |
| `PENDING` | Open task scheduled but not yet completed | No |
| `FLAGGED` | Completed with audit failure or cash discrepancy | Yes |
| `MISSED` | Shift closed without required task completion | Yes |

## 4. Reporting Caveats

- As of 2026-08-01 05:00:00, execution tables `store_tasks`, `store_audits`, `store_visits`, and `cash_drawer_counts` contain 0 records; queries must handle NULL completion aggregates.
- Store registers total 18 across 20 stores; exactly 2 stores do not operate retail POS registers and must be excluded from cash count audits.
- All store locations operate in the `America/Los_Angeles` time zone; dial-in audits must be timestamped before the earliest shift template start of 05:30.
- Quality reviews aggregate through 6 districts and 3 regions; unassigned audit items default to store-level review only.