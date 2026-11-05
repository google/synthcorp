# Roast & Ritual Enterprise Business Glossary & KPI Handbook (Version 2.0)

Effective Day 16 (2026-08-16), superseding Version 1.0. Governs reporting across 26 stores, 2 brands, and legacy Bean Barn POS integrations.

## 1. Terminology

| Term | Definition |
| --- | --- |
| BarnTill | Legacy POS deployed across the 6 acquired Bean Barn stores (`bb_store_to_store_xref`). |
| Unified Receipt | Harmonized POS transaction entity represented in `int_receipts_unified` and `fct_receipts`. |
| Inclusive Tax | Flat 7.25% sales tax embedded directly within legacy Bean Barn gross sales amounts. |
| Settled Sale | Finalized customer purchase ticket mapped from legacy POS status code `S` to unified `ZREL`. |

## 2. Bespoke Metric Formulas & Targets

- **Chain Net Sales (`CHAIN_NET_SALES`)**: Consolidated sales across Roast & Ritual and Bean Barn stores. Formula reads Roast & Ritual net sales and Bean Barn gross ticket totals: `SUM(rr_net_sales) + SUM(bb_settled_ticket_gross / 1.0725)`.
- **Legacy Comp Ratio (`LEGACY_COMP_RATIO`)**: Ratio of Bean Barn complimentary drinks to settled volume: `COUNT(tickets WHERE status = 'C') / COUNT(tickets WHERE status = 'S')`. Column read: legacy ticket `status`. Operational target threshold: `< 0.035` (3.5%).

## 3. Legacy POS Status Encodings

| Stored Value | Unified Code | Meaning | Counts in Chain Net Sales |
| --- | --- | --- | --- |
| `S` | `ZREL` | Settled/Released customer sale ticket | Yes |
| `V` | `ZVOID` | Voided ticket prior to completion or refunded | No |
| `C` | `ZCOMP` | Complimentary manager drink/food ticket | No |
| `T` | *None* | Training mode ticket; excluded from migration aggregates | No |

## 4. Reporting Caveats

- Version 2.0 rules apply strictly to Day 16 (2026-08-16) onward; reporting for Day 1 through Day 15 must use Version 1.0 standards.
- Bean Barn historical gross amounts require division by `1.0725` before summing into net financial reports to remove inclusive tax.
- Training records (`status = 'T'`) are discarded during ingestion and must not appear in any financial marts.
- Bean Barn store cross-references require mapping through `bb_store_to_store_xref` to align the 6 acquired locations with enterprise `dim_store`.