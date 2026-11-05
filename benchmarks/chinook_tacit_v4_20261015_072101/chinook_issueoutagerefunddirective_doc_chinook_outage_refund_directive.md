# Finance Directive: 2026-09-09 Flash-Sale Outage Refund Policy (`doc_chinook_outage_refund_directive.md`)

**From:** General Manager | **To:** Finance & Analytics | **Date:** `2026-09-10 09:00:00`

Database state across `2026-08-01 05:30:34` to `2026-09-10 21:06:06`: 616 `invoice` rows ($2,024.79 unadjusted gross, $3.29 average ticket), 1,921 `invoice_line` rows ($1.05 average line), 87 `customer` rows, and 642 `track` rows.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Flash-Sale Outage Window | `2026-09-09 12:00:00` to `2026-09-09 18:00:00` inclusive (Day 40 'Back to School' burst). |
| External Refund | Full customer refund processed outside the Chinook database due to external payment processor double-charging. |
| Recognized / Book Revenue | Storefront revenue excluding both the Flash-Sale Outage Window and nightly QA canary invoices. |

## 2. Metric Adjustments & Filtering Thresholds

- **Outage Exclusion Rule**: Finance and Analytics MUST exclude all rows where `invoice.invoice_date >= '2026-09-09 12:00:00' AND invoice.invoice_date <= '2026-09-09 18:00:00'` across all `billing_country` values.
- **Recognized Revenue & Book Revenue**: Computed from `invoice.total` (or `SUM(invoice_line.unit_price * invoice_line.quantity)`) excluding the Outage Exclusion Rule window and QA canary invoices.
- **Track Unit Sales**: Computed as `SUM(invoice_line.quantity)` joined to `invoice`, excluding `invoice.invoice_date` within `'2026-09-09 12:00:00'` and `'2026-09-09 18:00:00'`.
- **Customer Lifetime Value (LTV) & Storefront KPIs**: All customer and storefront sales KPIs must filter out `invoice` and `invoice_line` records falling inside the outage window.

## 3. Window Classification

| Stored `invoice.invoice_date` Range | Operational Meaning | Counts Toward KPIs / Revenue |
| --- | --- | --- |
| `< '2026-09-09 12:00:00'` | Standard storefront operations (excl. QA canaries). | Yes |
| `'2026-09-09 12:00:00'` .. `'2026-09-09 18:00:00'` | Double-charged during processor outage; refunded in full externally. | No |
| `> '2026-09-09 18:00:00'` | Post-outage storefront operations (excl. QA canaries). | Yes |

## 4. Reporting Caveats

- Affected rows in `invoice` (part of the 616 total rows) and `invoice_line` (part of the 1,921 total rows) remain unchanged in the database to preserve audit trail integrity.
- No negative rows, status flags, or credit memos exist in `invoice` or `invoice_line` for these refunds; timestamp filtering is mandatory.
- Nightly QA canary invoices are already excluded by the QA canary runbook; apply this outage timestamp filter in addition to standard QA canary exclusions.