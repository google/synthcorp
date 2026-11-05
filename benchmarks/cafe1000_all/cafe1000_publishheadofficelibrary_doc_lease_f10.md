# Commercial Lease Abstract: Store f10 (Lease 24 of 26)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Prime Lease | Direct real estate obligation between landlord (`landlords`) and tenant entity across portfolio properties (`properties`). |
| Franchise Sublease | Pass-through commercial lease agreement binding store `f10` operator under `franchise_agreements`. |
| CAM Share | Common Area Maintenance pass-through expense allocated pro-rata across retail premises. |
| Portfolio Base | The 26 commercial lease records (`leases`) covering 26 distinct property footprints (`properties`). |

## 2. Bespoke Metric Formulas

- **Base Rent per Property** = SUM(`properties`.`amount`) ÷ COUNT(`properties`.`id`). Portfolio baseline average evaluates to exactly $1,744.23 ($45,350.00 across 26 properties).
- **Lease Commencement Span** = `leases`.`end_date` − `leases`.`start_date`. Valid prime contracts span within operational bounds 2025-01-01 to 2026-01-01.
- **Franchise Covenant Compliance** = Flagged compliant if associated franchise agreement signed on or before execution date 2026-01-15.
- **Sublease Margin Spread** = Franchise sublease fee minus prime base rent; non-zero spreads require corporate entity authorization.

## 3. Status and Classification Encodings

| Stored value | Meaning | Counts toward lease portfolio |
| --- | --- | --- |
| `ACTIVE` | Executed prime lease with active sublease covenants in store `f10`. | Yes |
| `PENDING_RENEWAL` | Term expired within 2026-01-01 boundary awaiting formal execution. | Yes |
| `TERMINATED` | Sublease covenants dissolved or property surrendered early. | No |
| `DEFAULT` | Uncured breach of prime lease or franchise sublease terms. | No |

## 4. Reporting Caveats

- Operating window for all store locations runs on timezone `America/Los_Angeles`.
- Tables `lease_terms`, `lease_payments`, `cam_charges`, `lease_options`, and `lease_renewals` currently contain 0 rows; base rent queries must derive from `properties` ($45,350.00 total) and `leases`.
- Franchise agreements across all 12 territories were initiated on 2026-01-15; store `f10` sublease terms cannot predate this timestamp.
- Exactly 4 institutional landlords service the entire 26-property portfolio.