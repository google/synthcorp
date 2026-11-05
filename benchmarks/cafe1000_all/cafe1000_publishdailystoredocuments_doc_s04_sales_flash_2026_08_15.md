# Store s04 Daily Sales Flash Reference

Operational flash metrics cover stores 1 through 8, focusing on Store s04 (`store_id = 4`) and register reconciliations across 28 Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales extracted from daily register closing reports (`pos_z_reports` / Z-reports). |
| Total Void Count | Count of fully invalidated or aborted tickets in `receipt_voids` and `pos_voids_raw`. |
| Register Reconciliation | Daily balancing record in `register_reconciliations` comparing drawer cash to POS tender sums. |
| Store s04 POS Data | Dedicated transactional partition (`pos_s04_tickets`, `pos_s04_ticket_items`, `pos_s04_tenders`). |

## 2. Bespoke Metric Formulas & Thresholds

- **Store Flash Net Sales**: Flash net revenue per unit; Store s04 reports exactly $900.88 (`zrel_net_sales`), ranking fourth among reporting stores (Store 1: $1,673.49; Store 2: $1,556.20; Store 8: $1,159.27; Store 6: $1,089.51; Store 3: $893.78; Store 5: $863.72; Store 7: $464.78).
- **Void Volume Threshold**: Set to `void_count = 0` for all 8 stores during the flash reporting snapshot.
- **Store s04 Cumulative Gross Ticket Sales**: SUM(`pos_s04_tickets.total_amount`) across 1,187 tickets equals $12,497.67 (average ticket $10.53).
- **Store s04 Tender Reconciliation Total**: SUM(`pos_s04_tenders.amount`) across 1,129 tenders equals $13,205.09 (average ticket $11.70).

## 3. Status Code Encodings

| Stored Value | Meaning | Counts Toward Flash Sales |
| --- | --- | --- |
| `ZREL` | Released register Z-report daily closing state. | Yes |
| `VOID` | Cancelled POS ticket recorded in `pos_voids_raw` (198 rows total). | No |
| `REFUND` | Settled return recorded in `refunds` (24 rows, $104.00 total). | No |

## 4. Reporting Caveats

- Store s04 item detail (`pos_s04_ticket_items`, 2,879 rows, $12,861.35) excludes modifier additions stored in `receipt_line_modifiers`.
- Operational window for `pos_s04_z_reports` (28 rows) spans 2026-08-01 to 2026-08-14; unclosed register sessions on 2026-08-15 do not produce ZREL figures.
- Enterprise-wide `pos_voids_raw` holds 198 records, but daily flash snapshots for stores 1–8 reflect 0 active voids for the flash window.
- Overall cash variances in `int_cash_variances` across 126 records reflect a net deficit of $-15.00 (average $-0.12).