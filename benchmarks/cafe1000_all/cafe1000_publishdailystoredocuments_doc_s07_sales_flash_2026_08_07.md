# Store s07 Daily Sales Flash & Reconciliations

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL | Z-Report register sales release figure reconciled against register drawer counts. |
| Sales Flash | Daily snapshot aggregating register net sales and void counts across operational units. |
| Register Reconciliation | End-of-day balancing record in `register_reconciliations` matching drawer counts to POS totals. |
| Receipt Void | Cancelled transaction stored in `receipt_voids` and extracted into `pos_voids_raw`. |

## 2. Bespoke Metrics & Thresholds

- **ZREL Net Sales** = SUM(`pos_s07_tickets.total_amount`) minus returns; Store 7 daily sales flash records $699.58 out of an 8-store group total of $7,247.46.
- **Void Count** = COUNT(`receipt_voids.receipt_id`) per store day; Store 7 threshold is 0 voids (estate total: 106 `receipt_voids`, 85 `pos_voids_raw`).
- **Store Average Ticket** = SUM(`pos_s07_tickets.total_amount`) ÷ COUNT(`pos_s07_tickets.ticket_id`); Store 7 historical baseline is $9.03 across 507 tickets.
- **Drawer Balance Variance** = `cash_drawer_counts.counted_amount` − `register_reconciliations.expected_amount`; threshold is $0.00 across 126 register sessions.

## 3. Status Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Reconciled register sales released to flash report | Yes |
| `VOID` | Voided transaction logged in `receipt_voids` | No |
| `CLOSED` | Fully balanced session in `register_reconciliations` | Yes |
| `OPEN` | Active register session prior to Z-report generation | No |

## 4. Reporting Caveats

- Store s07 daily flash reports $699.58 net sales and 0 voids; remaining store totals are s01: $1,197.95, s02: $1,242.65, s03: $721.79, s04: $817.99, s05: $729.47, s06: $753.02, and s08: $1,085.01 (all reporting 0 voids).
- Operational window for `pos_s07_z_reports` covers 2026-08-01 through 2026-08-06 (12 rows); current flash data captures intraday sales prior to simulation timestamp 2026-08-07 15:30:00.
- POS sync failures (`pos_sync_errors`) contain 2 rows; unreleased tickets will not populate flash reporting until synced.
- Cumulative Store 7 volume spans 507 tickets ($4,577.00 gross revenue) and 491 tenders ($4,925.26 gross tender amount).