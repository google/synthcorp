# Bean Barn POS Ticket Migration Reference

Migration specifications, key mappings, and audit verification summary for Bean Barn POS ticket ingestion into core analytical tables as of 2026-08-22.

## 1. Terminology

| Term | Definition |
| --- | --- |
| `receipt_id` | Deterministic surrogate key generated as `10000000 + ticket_id` from legacy `bb_tbl_ticket`. |
| Register Session Provision | Register mapping allocating legacy stores to synthetic terminals across 24 `registers` and 402 `register_sessions`. |
| Tax-Inclusive Extract | Legacy pricing where tax is backed out of `line_total` using active `bb_tbl_tax_rate` entries. |
| Discount Allocation | Proration of ticket discounts to individual items on `receipt_lines` based on gross item subtotal share. |

## 2. Metric Formulas and Backfill Thresholds

- **Deterministic ID** = `10000000 + bb_tbl_ticket.ticket_id`, mapped directly into `receipts.receipt_id`.
- **Pre-Tax Line Amount** = `bb_tbl_ticket_line.line_total` ÷ (1.0 + `bb_tbl_tax_rate.rate_value`), backing out embedded sales tax.
- **Line Discount Allocation** = (`bb_tbl_ticket_line.line_total` ÷ `bb_tbl_ticket.subtotal`) × ticket discount pool.
- **Backfill Error Threshold** = Error count in `wh_backfill_errors` divided by entries in `wh_backfill_queue`; current run logs 6 errors out of 126 queued jobs.

## 3. Migration Dataset Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `bb_tbl_ticket` | Legacy source tickets (13,677 rows, $120,484.00) | Yes |
| `bb_tbl_ticket_migrated_bak_20260822` | Validated backfill ticket archive (13,551 rows, $119,380.50) | Yes |
| `bb_tbl_ticket_line_migrated_bak_20260822` | Validated item lines archive (21,818 rows, $115,311.75) | Yes |
| `wh_backfill_queue` | Partition job status entries (126 rows, 2026-07-18 to 2026-08-21) | No |
| `wh_backfill_errors` | Pipeline exceptions awaiting retry (6 rows, 2026-08-16 to 2026-08-21) | No |

## 4. Reporting Caveats

- Total unified receipts reach 30,418 rows ($308,087.43) spanning 2026-07-18 to 2026-08-22; join on `receipt_id >= 10000000` to isolate migrated Bean Barn receipts.
- 126 legacy ticket records (`bb_tbl_ticket` 13,677 vs migrated 13,551) remain unmigrated due to missing tender reconciliation.
- 6 backfill errors exist in `wh_backfill_errors` between 2026-08-16 and 2026-08-21 and must be resolved before finalizing monthly statements.
- Store reconciliation covers 6 Bean Barn locations via `bb_store_to_store_xref` assigned across 24 register entities.