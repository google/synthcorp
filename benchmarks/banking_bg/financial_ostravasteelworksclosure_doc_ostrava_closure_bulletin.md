# Ostrava Steelworks Closure — Joint HR & Risk Operational Bulletin

Effective `2026-09-14 09:00:00` across `12` rows in `district`, `200` in `client` (`1947-02-22` to `2008-06-10`), `180` in `account` (`2024-10-11` to `2026-04-02`), `216` in `disp`, and `8201` in `trans` (`2024-10-11` to `2026-09-14 22:57:50`; `$21,119,858.95` gross, `$2,575.28` average).

## 1. Terminology

| Term | Definition |
| --- | --- |
| `Ostrava-mesto` | Target `district` of the `2026-09-14 09:00:00` steelworks closure. |
| `reclassified Z to N` | Internal code phrase applied to `~40%` of `Ostrava-mesto` `client` records at `2026-09-14 09:00:00`, halting recurring payroll credits. |
| Relocation withdrawal | Immediate one-off `VYBER` cash withdrawal on owned `account` rows for living and relocation expenses following the `Ostrava-mesto` closure. |
| Residual balance | Post-withdrawal `trans` balance floor of `0`–`500` CZK on affected `account` rows. |

## 2. Metrics & Thresholds

- **Affected Client Share** = COUNT(`client` WHERE status is `reclassified Z to N`) ÷ COUNT(`client` in `Ostrava-mesto`) ≈ `40%`.
- **Post-Closure Residual Balance** = `trans` running balance after the one-off `VYBER` withdrawal on `2026-09-14`, bounded strictly between `0` and `500` CZK.
- **Closure Withdrawal Amount** = Pre-closure `account` balance minus residual balance (`0`–`500` CZK), posted as a single `VYBER` row in `trans`.

## 3. Encodings

| Stored value | Meaning | Counts toward active payroll |
| --- | --- | --- |
| `Z` | Pre-closure `client` classification code (undecoded per policy). | Yes |
| `N` | Post-closure `client` classification code for `reclassified Z to N` (undecoded per policy). | No |
| `VYBER` | Cash withdrawal transaction code in `trans`; captures the one-off living and relocation drawdown. | No |

## 4. Reporting Caveats

- Recurring payroll credits cease at `2026-09-14 09:00:00` for any `client` `reclassified Z to N`, while `permanent_order` retains `270` rows (`$429,526.00` gross, `$1,590.84` average) and `loan` retains `53` rows (`2025-09-01` to `2026-09-09 10:47:09`; `$3,967,382.00` gross, `$74,856.26` average).
- Only owned accounts linked via `disp` (`216` rows across `180` accounts and `86` `card` rows) experience the immediate `VYBER` drawdown to `0`–`500` CZK.
- `view_district_count_2026_08_30` (`1` row), `view_monthly_executive_kpis_2026_08_30` (`1` row), and `view_current_month_district_risk_2026_08_30` (`12` rows, matching `district_risk_monthly`) precede `2026-09-14 09:00:00` and exclude the `255` executed closure transactions.