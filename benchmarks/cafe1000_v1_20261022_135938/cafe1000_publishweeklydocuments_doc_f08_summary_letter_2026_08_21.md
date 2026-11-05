# Franchisee f08 Weekly Pack Reference — Week Ending 2026-08-21

Operational and settlement reference for franchisee `f08` covering the weekly cycle ending 2026-08-21 18:00:00 (simulation timestamp 2026-08-21 17:00:00).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Weekly financial package stored in `fr_f08_weekly_pack` (3 rows compiled across cycle). |
| Daily Sales Report | Daily store filing in `fr_f08_daily_sales` (20 rows) and enterprise `franchise_daily_sales_reports` (240 rows). |
| Royalty Base | Net sales total extracted for royalty calculations in `franchise_royalty_summary` (36 rows network-wide). |
| Inventory Position | Ingredient and stock line balances stored in `fr_f08_daily_inventory` (120 rows logged). |

## 2. Metrics

- **Weekly Net Sales** = SUM(`gross_revenue` − `discount_amount` − `refund_amount`) from `fr_f08_daily_sales`; cumulative 20 daily records equal $1,180.00 gross revenue (average $59.00/day).
- **Royalty Base Calculation** = Base revenue applied against agreement fee schedules; network `franchise_royalty_summary` records $188,220.00 total across 36 statements (average $5,228.33).
- **Store Receipt Count** = COUNT(`ticket_id`) from POS feeds; store terminal table `pos_s08_tickets` records 1,823 tickets ($19,621.89 gross, average ticket $10.76).
- **Settlement Summary** = SUM(`settlement_amount`) in `card_settlements` (168 transactions network-wide, $3,984.28 gross) cross-referenced to `pos_s08_tenders` (1,763 tenders, $20,924.98 gross).

## 3. Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `ACTIVE` | Agreement in effect since 2026-01-15 across all 12 `franchise_agreements`. | Yes |
| `ZREL` | Released member state verified in daily audit views (`view_member_zrel_count_2026_08_21`). | No |
| `VOID` | Cancelled register transactions logged in POS feeds (`receipt_voids` has 316 rows). | No |

## 4. Reporting Caveats

- `fr_f08_daily_sales` and `fr_f08_daily_labor` span 2026-08-01 to 2026-08-20; transactions for 2026-08-21 are open pending the 18:00:00 cutoff.
- Enterprise table `franchise_weekly_packs` contains 0 rows; all weekly reporting queries must target the franchisee table `fr_f08_weekly_pack`.
- Agreement terms begin 2026-01-15; no historical adjustments prior to this date are permitted in franchise settlement models.
- Network compliance records are validated via `view_weekly_franchise_compliance_2026_08_21` (240 total inspection rows).