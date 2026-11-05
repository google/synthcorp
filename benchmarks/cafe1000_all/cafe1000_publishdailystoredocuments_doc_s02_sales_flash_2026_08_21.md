# Store s02 Daily Sales Flash Reference

Operational flash metrics and reconciliation parameters for store s02 (`store_id = 2`) and network peer locations.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue extracted from daily register Z-reports (`pos_z_reports`, `pos_s02_z_reports`) after discounts and before sales tax. |
| Daily Sales Flash | Rapid intraday/close snapshot aggregated across stores before general ledger posting (`view_daily_sales_flash_summary_2026_08_21`). |
| Total Void Count | Sum of canceled tickets or lines logged in `pos_voids_raw` or flagged prior to register reconciliation. |

## 2. Bespoke Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`pos_s02_tickets.total_amount`) − SUM(`pos_discounts_raw.amount`); store 2 flash benchmark is $1,841.07 against network peer average.
- **Void Ticket Count** = COUNT(`pos_voids_raw.void_id`); flash threshold requires exact matching with store `void_count` (0 voids for store 2 flash).
- **Average Ticket Value** = SUM(`pos_s02_tickets.gross_amount`) ÷ COUNT(`pos_s02_tickets.ticket_id`); store 2 benchmark is $10.87 across 2,537 historical tickets.
- **Drawer Reconciliation Variance** = SUM(`cash_drawer_counts.actual_amount`) − SUM(`register_reconciliations.expected_amount`); spans 378 register reconciliation events.

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Z-report released net sales transaction | Yes |
| `VOID` | Cancelled pre-tender or post-tender void line | No |
| `REFUND` | Settled transaction reversal logged in `refunds` | No |

## 4. Reporting Caveats

- Store 2 flash net sales of $1,841.07 represents the highest single-day flash in the 8-store batch (store 7 is lowest at $885.26; store 1: $1,728.79; store 3: $984.92; store 4: $1,041.50; store 5: $1,299.16; store 6: $1,198.36; store 8: $1,244.52).
- All 8 stores in the reporting flash reflect `void_count = 0`.
- Store 2 lifetime operational volume in the system stands at 2,537 tickets ($27,587.74 gross) and 60 Z-reports across the window 2026-08-01 to 2026-08-20.
- Flash figures exclude off-POS adjustments tracked in `dd_adjustments` (68 rows) and `ue_disputes` (73 rows).