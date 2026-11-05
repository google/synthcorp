# Master Data Governance Standards Reference

Governs master entity codes across 1 company, 2 brands, 20 stores, 40 products, 6 suppliers, 4 service vendors, and 32 GL accounts as of 2026-08-01 05:00:00.

## Terminology

| Term | Definition |
| --- | --- |
| Store Number | Unique identifier for retail units across 3 regions and 6 districts. |
| Vendor Code | Master identifier assigned to 6 inventory suppliers or 4 service vendors. |
| SKU | Unique code assigned across the 7-level `product_hierarchy` (40 `products`). |
| COA Hierarchy | Chart of accounts structure spanning 32 `gl_accounts` across 4 `cost_centers`. |

## Entity Metrics & Price Formats

- **Product Catalog Unit Price** = `products.retail_price`. Catalog baseline across 40 records sums to $482.25 (average ticket $12.06).
- **Price List Item Valuation** = SUM(`price_list_items.price`). Exactly 120 items across 3 price zones and 3 price lists totaling $7,260.00 (mean $60.50).
- **Supplier Base Cost** = SUM(`supplier_price_lists.unit_price`). Covers 40 catalog entries across 6 suppliers totaling $820.00 (mean $20.50).
- **Purchase Order Committed Spend** = SUM(`purchase_orders.total_amount`). Exactly 16 purchase orders dated 2026-08-01 totaling $4,520.00 (average $282.50 across 48 lines).

## Master Data Hierarchy Sequences

| Segment / Entity | Table Source | Entity Count | Hierarchy / Grouping Context | Valid Status |
| --- | --- | --- | --- | --- |
| Retail Outlets | `stores` | 20 rows | 3 regions, 6 districts, 12 franchisees | Yes |
| Stock Keeping Units | `products` | 40 rows | 7 product hierarchy nodes | Yes |
| Trade Creditors | `suppliers` | 6 rows | Primary inventory replenishment vendors | Yes |
| Maintenance Creditors | `service_vendors` | 4 rows | Facility and equipment service providers | Yes |
| General Ledger | `gl_accounts` | 32 rows | Financial accounts mapped to 4 cost centers | Yes |

## Reporting Caveats

- All 20 `stores` operate strictly in the `America/Los_Angeles` timezone; aggregate cross-district metrics using this single timezone offset.
- Exactly 12 of the 20 store locations operate under 12 active `franchise_agreements` signed on 2026-01-15; remaining stores are company-operated.
- Fixed asset ledgers map exactly 4 `fixed_assets` entries to 4 `depreciation_schedules` records totaling $7,950.00 depreciation as of 2026-08-01.