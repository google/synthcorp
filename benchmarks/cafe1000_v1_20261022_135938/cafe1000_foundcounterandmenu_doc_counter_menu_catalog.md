# Roast & Ritual — Counter Operations & POS Reference

Operational configuration across 20 stores (America/Los_Angeles) and 18 registers as of 2026-08-01 01:00:00.

## Terminology

| Term | Definition |
| --- | --- |
| `REG1` | Primary counter terminal with dedicated operational cash drawer. |
| `REG2` | Secondary counter terminal / auxiliary register. |
| `Menu Line` | Catalog partition in `menu_lines` (4 active catalog lines). |
| `Modifier Option` | Item add-on from `modifier_options` mapped across 3 modifier groups. |

## Metric Formulas

- **Base Menu Price** = `menu_items.price` denominated in USD; catalog of 16 items totals $69.50, averaging $4.34.
- **Historical Price Benchmark** = SUM(`menu_item_price_history.price`) ÷ COUNT(`menu_item_price_history.id`); across 16 recorded rows totaling $136.00, average is $8.50.
- **Modifier Unit Add-on** = `modifier_options.price_adjustment` in USD; 8 options sum to $6.30, averaging $0.79.
- **Register Deployment Rate** = COUNT(`registers.id`) ÷ COUNT(`stores.id`); 18 registers across 20 stores yields 0.90 terminals per store.

## Status Encodings and Tiers

| Stored Value | Meaning | Counts toward counter ops |
| --- | --- | --- |
| `REG1` | Standard primary cash drawer register | Yes |
| `REG2` | Standard secondary/overflow register | Yes |
| `Bronze` | Base loyalty tier | Yes |
| `Silver` | Mid-tier loyalty tier | Yes |
| `Gold` | Premium loyalty tier | Yes |

## Reporting Caveats

- 18 registers are deployed across 20 store locations; two stores have zero assigned POS terminals.
- Current simulation state contains 0 records in `receipts`, `register_sessions`, and `cash_drawer_counts`; operational drawer balances cannot be computed from transactions.
- Historical prices in `menu_item_price_history` average $8.50 compared to active `menu_items` average of $4.34.
- All POS transactions and catalog pricing schedules are denominated strictly in USD under `America/Los_Angeles` local time.