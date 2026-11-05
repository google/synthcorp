# Drink-Customization Training Notes & Barista Certification Roster

Course `'Drink Customization & Alternative Milk Standards'` completed on `2026-08-07` (as of `2026-08-07 15:00:00`). Covers 10 `training_completions` across 14 total `employees` (`job_roles`: 6, `training_courses`: 5) and governs POS ring-up across 3 `modifier_groups`, 8 `modifier_options`, and 2,384 `receipt_line_modifiers` ($1,445.25 gross revenue).

## 1. Terminology & Customization Standards

| Term | Definition |
| --- | --- |
| Alternative Milk Aeration | Steam Oat Milk and Soy Milk to 140°F–145°F max to prevent protein splitting; log checks in `temperature_readings` (56 rows). |
| Dedicated Pitcher Sanitation | Purge steam wands and sanitize allergen-dedicated pitchers per `sanitation_checks` (14 rows, `2026-08-01` to `2026-08-07`). |
| Espresso & Decaf Workflow | Calibrate extraction between 26.0 and 30.0 seconds (`grinder_calibrations`: 14 rows); pull decaf shots using dedicated portafilters. |
| POS Ring-Up Verification | Every kitchen ticket customization must match a `modifier_options` row recorded on `receipt_line_modifiers`. |

## 2. Modifier Pricing & Operational Metrics

- **Oat Milk Upcharge**: +$0.75 per beverage line in `receipt_line_modifiers`.
- **Soy Milk Upcharge**: +$0.65 per beverage line in `receipt_line_modifiers`.
- **Syrup & Shot Upcharge**: +$0.50 per applicable pump/shot option in `modifier_options` (8 options; sum of prices $4.95, average $0.62).
- **Modifier Attach Revenue**: `SUM(receipt_line_modifiers)` = $1,445.25 across 2,384 records ($0.61 average), on top of 3,240 `receipt_lines` ($13,807.00 gross, $4.26 average) and 1,596 `receipts` ($19,975.39 gross).

## 3. Certified Staff Roster (`2026-08-07`)

| `completion_id` | `employee_id` | `full_name` | `role_name` | `score` | Counts as Certified |
| --- | --- | --- | --- | --- | --- |
| 10 | 10 | Hana Takahashi | `barista` | 100.0 | Yes |
| 9 | 1 | Devon Patel | `store manager` | 97.5 | Yes |
| 1 | 6 | Elena Rostova | `shift lead` | 97.5 | Yes |
| 4 | 7 | Tariq Al-Mansoor | `porter` | 97.5 | Yes |
| 2 | 9 | Marcus Sterling | `roaster` | 97.5 | Yes |
| 7 | 8 | Chloe Dubois | `barista` | 95.0 | Yes |
| 6 | 11 | Caleb Vance | `store manager` | 95.0 | Yes |
| 3 | 13 | Liam O'Connor | `shift lead` | 95.0 | Yes |
| 5 | 4 | Amara Okafor | `assistant manager` | 92.5 | Yes |
| 8 | 12 | Sofia Rodriguez | `barista` | 90.0 | Yes |

## 4. Reporting Caveats

- Only 10 of 14 `employees` appear in `training_completions`; 4 employees remain uncertified for this course as of `2026-08-07`.
- Base drink revenue in `receipt_lines` ($13,807.00) excludes `receipt_line_modifiers` ($1,445.25); sum both tables when auditing customized beverage sales.
- Unrung modifiers distort ingredient depletion across `recipes` (16 rows), `recipe_components` (25 rows), and `stock_movements` (653 rows).