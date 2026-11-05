# Store s07 Daily Sales Flash & Void Reference

Flash net sales and register reconciliation reference for Store s07 (`store_id = 7`) across 8 corporate stores evaluated through simulation timestamp 2026-08-22 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Flash report net revenue derived from closed POS register sessions and terminal Z-reports. |
| Void Count | Sum of aborted line/ticket instances prior to tender completion in `pos_voids_raw` or POS exports. |
| Register Reconciliation | End-of-day settlement comparing drawer physical cash against system sales across registers. |
| POS Export Batch | Staged ticket package per store session (`pos_export_batches`, 168 rows system-wide). |

## 2. Bespoke Metrics & Operational Formulas

- **Flash ZREL Net Sales**: Stored metric aggregating net sales per store. Store s07 generates exactly $1,400.35 in flash reporting across registers (network stores 1–8 range from $998.13 to $1,798.90).
- **Store s07 Void Count**: Count of invalidated item/ticket transactions in flash window. Store s07 reflects `void_count = 0` (0 voids recorded across all stores 1–8 in the daily flash extract).
- **POS Ticket Total**: SUM(`gross_amount` or tender totals) in `pos_s07_tickets` ($19,164.55 across 1,759 tickets, average ticket $10.90).
- **Line Modifier Attach**: SUM(`modifier_price`) in `receipt_line_modifiers` totaling $20,797.85 across 28,676 modifier rows system-wide.

## 3. Flash Dataset Breakdown (Stores 1–8)

| Store ID | Stored ZREL Net Sales | Flash Void Count | Counts Toward Flash Revenue |
| --- | --- | --- | --- |
| `1` | $1,726.55 | 0 | Yes |
| `2` | $1,798.90 | 0 | Yes |
| `3` | $1,058.28 | 0 | Yes |
| `4` | $1,153.87 | 0 | Yes |
| `5` | $1,234.55 | 0 | Yes |
| `6` | $1,088.97 | 0 | Yes |
| `7` (s07) | $1,400.35 | 0 | Yes |
| `8` | $998.13 | 0 | Yes |

## 4. Reporting Caveats

- `pos_s07_z_reports` contains 42 Z-reports logged between 2026-08-01 and 2026-08-21; transactions after 2026-08-21 are unfinalized.
- Store s07 detailed tenders (`pos_s07_tenders`) sum to $20,369.70 across 1,695 tenders, which exceeds net ticket sales ($19,164.55) due to tips and tax reconciliation.
- Total raw POS voids across all stores in `pos_voids_raw` stand at 297 rows and `receipt_voids` at 330 rows, but flash void counts reflect 0 for this reporting snapshot.