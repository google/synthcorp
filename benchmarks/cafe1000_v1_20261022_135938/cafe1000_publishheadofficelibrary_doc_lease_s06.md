# Commercial Lease Abstract: Store s06 Reference

Operational lease reference for company store `s06` (Item 6 of 26 leases across 26 properties and 4 landlords). Leases executed between 2025-01-01 and 2026-01-01.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Leased Premises | Dedicated commercial retail unit for store `s06` recorded under `properties`. |
| CAM | Common Area Maintenance share allocated to the store tenant. |
| Base Rent | Fixed contractual rent scheduled prior to operational and CAM escalations. |
| Abstract Item | Position index in the master lease portfolio (item 6 of 26). |

## 2. Bespoke Metric Formulas & Thresholds

- **Portfolio Property Average Ticket**: SUM(`properties.amount`) ÷ COUNT(`properties.id`) = $45,350.00 ÷ 26 = $1,744.23.
- **Store Lease Expense Share**: Store `s06` base obligation assessed against portfolio gross property sum ($45,350.00 across 26 properties).
- **CAM Reconciliation Spread**: Discrepancy between billed estimated CAM and audited actuals; variance > 5% requires formal landlord inquiry.
- **Renewal Lead Time**: Written renewal notice required 180 days prior to lease term expiration date.

## 3. Entity & Portfolio Encodings

| Stored Entity / Identifier | Meaning | Active in Core Portfolio |
| --- | --- | --- |
| `s06` | Company Store Identifier (Store #6 of 20 total stores) | Yes |
| `leases` (26 rows) | Commercial real estate obligations across 4 landlords | Yes |
| `properties` (26 rows) | Real estate parcels totaling $45,350.00 gross property value | Yes |
| `America/Los_Angeles` | Base operational store timezone for store schedule and notice tracking | Yes |

## 4. Reporting Caveats

- Operating window for `leases` spans 2025-01-01 through 2026-01-01; do not join to unpopulated granular tables `lease_terms`, `cam_charges`, `lease_options`, or `lease_renewals` (all 0 rows).
- Property metrics average $1,744.23 per record; total lease portfolio volume is strictly 26 records across 4 designated landlords.
- Store `s06` belongs to the 20-store operational store network; franchise agreements (12 rows, executed 2026-01-15) do not apply to company-operated store `s06`.