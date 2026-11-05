# Franchisee f11 Weekly Pack Reference

Operational accounting reference for franchisee `f11` weekly settlement covering cycles through week ending 2026-08-21 18:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Weekly store compliance and settlement dataset in `fr_f11_weekly_pack` (3 rows). |
| Daily Sales Report | POS batch summary record in `fr_f11_daily_sales` (20 rows). |
| Inventory Position | Store-level stock recording in `fr_f11_daily_inventory` (120 rows). |
| Settlement Window | Active cycle starting 2026-08-01 and ending 2026-08-21 18:00:00. |

## 2. Bespoke Metrics

- **Weekly Net Sales**: SUM(`gross_amount`) from `fr_f11_daily_sales`; evaluates to $1,200.00 across 20 records (mean ticket $60.00).
- **Royalty Base**: Summed gross report amount in `fr_f11_daily_sales` matching territory agreement `f11` in `franchise_agreements` (12 rows total).
- **Receipt Counts**: COUNT(`transaction_id`) logged via daily reporting batches in `fr_f11_daily_sales` across 20 business days.
- **Inventory on Hand**: Snapshot SUM(`quantity_on_hand`) from `fr_f11_daily_inventory` across 120 ingredient and supply line records.
- **Labor Hours Reconciled**: SUM(`hours_worked`) across 20 daily shift records in `fr_f11_daily_labor`.

## 3. Status and Agreement Encodings

| Stored value | Meaning | Included in settlement |
| --- | --- | --- |
| `ACTIVE` | Agreement status in `franchise_agreements` dated 2026-01-15. | Yes |
| `SUBMITTED` | Daily store report posted in `fr_f11_daily_sales`. | Yes |
| `UNPOSTED` | Operations post-2026-08-20 pending register end-of-day. | No |

## 4. Reporting Caveats

- Daily store sales logs (`fr_f11_daily_sales`) only span 2026-08-01 through 2026-08-20; transactions for 2026-08-21 remain unclosed at simulation time 2026-08-21 17:00:00.
- Central table `franchise_weekly_packs` contains 0 rows; summary reporting reads directly from franchisee partition `fr_f11_weekly_pack` (3 rows).
- Schema tables `royalty_statements` and `franchise_fee_schedules` contain 0 rows; reference royalty aggregations reside in `franchise_royalty_summary` (36 rows, $188,220.00 gross).
- Operational simulation cut occurred at 2026-08-21 17:00:00, exactly one hour prior to the week-ending deadline of 2026-08-21 18:00:00.