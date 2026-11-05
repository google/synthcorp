# Enterprise Data Governance Charter: System of Record & Stewardship

LedgerLine (`qbo_`) is designated as the absolute golden system of record for enterprise wholesale revenue. Operational tables and staging pipelines serve ingestion and execution only.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Golden Record | Financial truth for wholesale revenue residing exclusively in LedgerLine (`qbo_*` tables). |
| Staging Layer | Ingestion zone containing raw point-of-sale data (`pos_*_raw` tables); non-authoritative. |
| Operational Layer | ERP execution tables (`wholesale_*`, `purchase_orders`); pending GL posting. |
| Dataset Registry | Enterprise data catalog managing 54 datasets across 18 data sources and 18 pipelines. |

## 2. Metric Formulas and Thresholds

- **Wholesale Golden Revenue** = SUM(`qbo_invoice_line.amount`) WHERE `qbo_invoice.doc_status = 'Closed'`. Operational `wholesale_invoices` must not be summed for certified reporting.
- **Ledger Discrepancy** = ABS(SUM(`wholesale_invoice_lines.total_amount`) − SUM(`qbo_invoice_line.amount`)). Threshold is strictly $0.00; any variance flags an audit hold.
- **Registry Compliance** = (Registered Datasets ÷ Total Active Tables). Current baseline requires all 54 tables in `dataset_registry` to have assigned data stewards across the 10 `access_roles`.

## 3. Data Layer Encodings

| Stored Layer / Prefix | Meaning | Authoritative for Revenue |
| --- | --- | --- |
| `qbo_` | LedgerLine accounting system of record | Yes |
| `wholesale_` | ERP wholesale execution tables (40 accounts, 3 tiers) | No |
| `pos_*_raw` | Staging ingestion tables from 18 store registers | No |
| `dc_` | Distribution center inventory and fulfillment logs | No |

## 4. Reporting Caveats

- Wholesale revenue queries must never pull from `wholesale_orders` or `wholesale_invoices`; LedgerLine (`qbo_invoice`, `qbo_invoice_line`) is the sole audit source.
- All 11 terms in `glossary_terms` (version 11) govern data dictionary naming; custom aliases in downstream views are prohibited.
- Operational access governance applies across 60 active `user_accounts` divided among 10 defined `access_roles`.
- Sync validation between the 40 `wholesale_accounts` and `qbo_customer` records must occur prior to period-end close.