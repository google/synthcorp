# Store s05 Daily Sales Flash Reference

Operational revenue flash and register reconciliation reference for Store s05 and network flash summaries as of 2026-08-03 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| `ZREL` | POS register end-of-day Z-Report released net revenue after applied discounts. |
| `void_count` | Number of cancelled or voided transactions captured during the reporting cycle. |
| Flash Summary | Daily provisional register snapshot stored in `view_daily_sales_flash_summary_YYYY_MM_DD`. |
| Z-Report | Final register batch balance record populated in `pos_s05_z_reports`. |

## 2. Metric Formulas

- **ZREL Net Sales** = `SUM(zrel_net_sales)` from `view_daily_sales_flash_summary_2026_08_03`; evaluates to $771.10 for Store 5 (`store_id = 5`).
- **Total Void Count** = `SUM(void_count)` from daily flash views; Store 5 records 0 voids against raw POS logs.
- **Ticket Item Revenue** = `SUM(price)` from `pos_s05_ticket_items` (372 records, gross amount $1,581.00, average $4.25).
- **Tendered Revenue** = `SUM(amount)` from `pos_s05_tenders` (161 records, gross amount $1,587.40, average $9.86).

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released register daily sales finalized via Z-Report batch. | Yes |
| `VOID` | Cancelled line or aborted transaction record in `pos_voids_raw`. | No |

## 4. Reporting Caveats

- Store 5 flash reports $771.10 net sales and 0 voids, while table `pos_s05_tickets` records 172 tickets totaling $1,532.39 gross revenue (average ticket $8.91).
- `pos_s05_z_reports` contains 4 closed batch runs covering the operational window 2026-08-01 through 2026-08-02.
- Across all 8 reporting stores, cumulative flash net sales total $6,632.65 with 0 voids logged across all store flash views.
- Card processing settlement reconciliations must match `register_reconciliations` (54 total rows across 18 registers).