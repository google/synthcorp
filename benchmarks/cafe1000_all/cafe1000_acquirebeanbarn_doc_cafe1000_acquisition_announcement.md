# Bean Barn Acquisition & BarnTill Integration Reference

## Terminology

| Term | Definition |
| --- | --- |
| BarnTill POS | Legacy POS system across acquired Bean Barn locations bb01 through bb06. |
| `bb_store_to_store_xref` | Cross-reference entity mapping 6 BarnTill stores (`bb_tbl_store`) into core `stores`. |
| `bb_tbl_item` | Acquired item catalog containing 40 products across 6 item categories (`bb_tbl_item_category`). |
| `bb_tbl_customer` | Acquired customer registry holding 2,400 legacy customer records. |
| `bb_tbl_terminal` | BarnTill hardware terminal register layer holding 6 provisioned units (1 per location). |

## Metric Formulas and Thresholds

- **Acquired item average price** = SUM(`bb_tbl_item_price.price`) / COUNT(`bb_tbl_item_price.item_id`). Evaluates to $820.00 / 40 = $20.50.
- **Store cross-reference completion** = COUNT(`bb_store_to_store_xref.store_id`) / COUNT(`bb_tbl_store.store_id`). Target threshold is 1.0 (6 of 6 mapped).
- **BarnTill staging ingestion count** = COUNT(`stg_bb_tickets.ticket_id`). Current state is 0 records as of 2026-08-15 08:00:00.
- **Terminal coverage ratio** = COUNT(`bb_tbl_terminal.terminal_id`) / COUNT(`bb_tbl_store.store_id`). Target baseline is 1.0 (6 terminals across 6 stores).

## Location and Status Encodings

| Stored value | Meaning | Counts toward retail network |
| --- | --- | --- |
| `bb01` | Bean Barn Store Location 01 | Yes |
| `bb02` | Bean Barn Store Location 02 | Yes |
| `bb03` | Bean Barn Store Location 03 | Yes |
| `bb04` | Bean Barn Store Location 04 | Yes |
| `bb05` | Bean Barn Store Location 05 | Yes |
| `bb06` | Bean Barn Store Location 06 | Yes |
| `ZREL` | Zero-revenue loyalty eligibility status code | No |

## Reporting Caveats

- All BarnTill transactional tables (`bb_tbl_ticket`, `bb_tbl_ticket_line`, `bb_tbl_ticket_tender`) and exports (`bb_bb01_*` through `bb_bb06_*`) contain 0 rows as of 2026-08-15 08:00:00; exclude Bean Barn from realized revenue queries.
- All staging tables `stg_bb_*` contain 0 rows; current unified reporting models (`int_receipts_unified` with 5,307 rows, `dim_store` with 21 stores) reflect Roast & Ritual base locations only.
- Corporate retail footprint spans 26 rows in `stores` and `leases`, but active transaction history is restricted to stores s01 through s08.
- Loyalty balances remain unmigrated: `bb_tbl_customer_points` contains 0 rows for the 2,400 customers in `bb_tbl_customer`.