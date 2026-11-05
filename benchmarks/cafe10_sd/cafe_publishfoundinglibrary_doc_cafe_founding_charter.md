# Specialty Cafe — Founding Charter (Day 1)

Established 2026-08-01 (snapshot 2026-08-01 04:30:00). Operating hours: 6:00 AM to 2:00 PM daily. Baseline state: 2 `registers`, 16 `menu_items`, 100 `loyalty_members`, 8 `employees`, 3 `suppliers`, and 56 `shift_assignments`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Founding Member | One of the 100 initial records in `loyalty_members` enrolled on 2026-08-01. |
| Founding Staff | One of the 8 initial records in `employees` hired on 2026-08-01. |
| Core Vendor | One of the 3 supply partners recorded in `suppliers`. |
| Menu Line | Product grouping in `menu_items` across 16 active items. |
| Settled Guest Subtotal | Ticket amount after loyalty discounts, prior to tax application. |

## 2. Metrics & Formulas

- **Mandatory Sales Tax** = 8.5% state and local tax applied to settled guest subtotals (after loyalty discounts).
- **Menu Catalog Sum** = $74.50 total across all 16 `menu_items` records, yielding an average item price of $4.66.
- **Roster Horizon** = 56 scheduled shifts in `shift_assignments` spanning 2026-08-01 to 2026-08-14.

## 3. Operational Encodings

| Table | Stored Value | Meaning | Active in Baseline |
| --- | --- | --- | --- |
| `registers` | `REG-01` | Front Espresso Counter POS | Yes |
| `registers` | `REG-02` | Side Pastry & Drip Counter POS | Yes |
| `menu_items` | `Espresso Classics` | Core espresso line | Yes |
| `menu_items` | `Latte & Specialty Drinks` | Flavored and milk-based line | Yes |
| `menu_items` | `Cold Brew & Iced` | Chilled beverage line | Yes |
| `menu_items` | `Bakery & Pastries` | Food and baked goods line | Yes |
| `loyalty_members` | `Bronze`, `Silver`, `Gold` | Loyalty program tier encodings | Yes |

## 4. Reporting Caveats

- At timestamp 2026-08-01 04:30:00 (prior to the 6:00 AM opening), `receipts`, `receipt_lines`, `register_reconciliations`, and `daily_sales_summary` contain 0 rows.
- All 100 `loyalty_members` and 8 `employees` carry an exact origination date of 2026-08-01.
- System setup logs reflect 7 total executed database transactions to initialize the Day 1 baseline state.