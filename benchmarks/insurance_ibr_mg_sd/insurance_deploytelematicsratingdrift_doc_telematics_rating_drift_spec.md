# Engineering & Actuarial Migration Specification: Personal Auto Telematics Rating Drift (Effective 2026-09-17 08:00:00)

Database state at `2026-09-17 08:00:00`: 4,743 rows in `insured_assets` (mirrored in `__snapshot_insured_assets_v1`), 4,406 rows in `policies` (`2025-08-02` to `2026-09-17`), and 13,448 rows in `policy_coverages`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| `forward_only` DDL migration | Schema alteration on `insured_assets` effective `2026-09-17 08:00:00` (Day 49) with zero historical backfill (`NULL` retained for `created_at < '2026-09-17 08:00:00'`). |
| `telematics_score` | Nullable `REAL` column on `insured_assets` bounded `0`–`100` for newly bound participating vehicles. |
| `telematics_discount_pct` | Nullable `REAL` column on `insured_assets` bounded `[0.05, 0.20]` (5% to 20%) for newly bound participating vehicles. |
| `__snapshot_insured_assets_v1` | Pre-migration baseline snapshot containing 4,743 rows. |

## 2. Metrics & Thresholds

- **Post-Migration Telematics Adoption Rate** = `COUNT(telematics_discount_pct)` ÷ `COUNT(*)` WHERE `asset_type = 'VEHICLE'` AND `created_at >= '2026-09-17 08:00:00'`.
- **Average Telematics Discount** = `AVG(telematics_discount_pct)` WHERE `asset_type = 'VEHICLE'` AND `created_at >= '2026-09-17 08:00:00'` (or `telematics_discount_pct IS NOT NULL`).
- **Valid Score & Discount Bounds**: For rows where `asset_type = 'VEHICLE'` and `created_at >= '2026-09-17 08:00:00'`, `telematics_score` must be between `0` and `100`, and `telematics_discount_pct` must be between `0.05` and `0.20`.

## 3. Asset Encodings & Baseline State

| Stored value (`asset_type`) | Meaning & Pre-Cutover Baseline (`2026-09-17 08:00:00`) | Eligible for Telematics |
| --- | --- | --- |
| `'VEHICLE'` | Personal auto asset. 2,814 total rows (2,814 unbackfilled `NULL` score and discount rows at cutover). | Yes (if `created_at >= '2026-09-17 08:00:00'`) |
| `'DWELLING'` | Property asset. 1,929 total rows (1,929 unbackfilled `NULL` score and discount rows at cutover). | No (always `NULL`) |

## 4. Reporting Caveats

- **Analytical Denominator Warning**: Analysts computing average telematics discounts or adoption rates MUST filter to post-migration records (`created_at >= '2026-09-17 08:00:00'`) or non-null `telematics_discount_pct`; never divide by the total 2,814 historical `asset_type = 'VEHICLE'` rows.
- **Historical Rating Drift**: All `asset_type = 'VEHICLE'` rows with `created_at < '2026-09-17 08:00:00'` retain `NULL` for both new columns; historical auto premium calculations relied exclusively on territory and driver tier.
- **COALESCE Hazard**: Do not apply `COALESCE(telematics_discount_pct, 0)` across unfiltered `insured_assets`, as it conflates 2,814 pre-cutover unbackfilled vehicles with 0% discount policies.