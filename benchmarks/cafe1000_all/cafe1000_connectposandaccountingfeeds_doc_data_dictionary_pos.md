# RitualPOS Export Feed Data Dictionary (pos_)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Landing Table | One of 20 raw tables prefixed `pos_` receiving immutable exports from RitualPOS. |
| Z-Report | Shift-closing cash reconciliation row in `pos_z_reports`; resets drawer accumulators. |
| X-Report | Non-resetting interim register read row in `pos_x_reports`. |
| Sync Error | Pipeline failure logged in `pos_sync_errors` referencing an unparseable payload or schema violation. |

## 2. Bespoke Metrics

- **Batch Ingest Completeness** = SUM(`records_ingested`) / SUM(`records_expected`) in `pos_export_batches`; threshold is 1.00.
- **Price Override Variance** = SUM(`override_price` - `base_price`) grouped by `item_id` in `pos_price_overrides_raw`.
- **Net Register Balance** = SUM(`cash_in_amount` - `cash_out_amount`) calculated from `pos_cash_events_raw`.
- **Tender Discrepancy** = `declared_amount` - `system_amount` from `pos_z_reports`; any non-zero value flags audit review.

## 3. Status Encodings

| Stored value | Meaning | Counts toward operational gross |
| --- | --- | --- |
| `COMPLETED` | Fully tendered transaction in `pos_tickets_raw` | Yes |
| `VOIDED` | Pre-tender or post-tender cancellation in `pos_voids_raw` | No |
| `OPEN` | Active unclosed register period in `pos_shift_raw` | No |
| `REJECTED` | Ingestion payload quarantined in `pos_sync_errors` | No |

## 4. Reporting Caveats

- As of simulation timestamp 2026-08-01 04:00:00, all 20 raw landing tables (`pos_export_batches`, `pos_tickets_raw`, `pos_tender_types`, `pos_tenders`, `pos_ticket_items_raw`, `pos_discounts_raw`, `pos_voids_raw`, `pos_employees_raw`, `pos_menu_raw`, `pos_modifiers_raw`, `pos_cash_events_raw`, `pos_z_reports`, `pos_x_reports`, `pos_tax_lines_raw`, `pos_loyalty_scans_raw`, `pos_gift_card_raw`, `pos_device_heartbeats`, `pos_sync_errors`, `pos_price_overrides_raw`, `pos_shift_raw`) contain exactly 0 rows.
- Device telemetry in `pos_device_heartbeats` maps to exactly 18 terminals configured in `registers` and `pos_terminal_configs` across 20 stores operating in `America/Los_Angeles`.
- Client build validation evaluates against 2 rows in `pos_software_versions` effective 2026-08-01 02:00:00.
- Total executed transactions across the simulation database total 58; raw POS staging must exclude staging tests prior to production load.