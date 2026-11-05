# Bean Barn Pre-Acquisition History Load Report

Pre-acquisition load executed at 2026-08-15 09:00:00 covering 2026-07-18 to 2026-07-31 (14 days) across 6 stores.

## Terminology

| Term | Definition |
| --- | --- |
| Ingestion Window | Pre-acquisition period from 2026-07-18 to 2026-07-31 across 6 acquired units in `bb_tbl_store`. |
| Ticket | Primary transaction header in `bb_tbl_ticket` (12,600 rows, $107,768.00 gross total). |
| Ticket Line | Individual item sales entry in `bb_tbl_ticket_line` (20,210 rows, $107,768.00 gross total). |
| Ticket Tender | Settlement row in `bb_tbl_ticket_tender` (11,858 rows, $101,589.50 settled amount). |
| Drawer Count | Cash drawer closing record in `bb_tbl_drawer_count` (84 rows, $54,600.00 total) across 252 shifts in `bb_tbl_shift`. |

## Metric Formulas and Thresholds

- **Net Line Sales**: `bb_tbl_ticket_line.line_amount` ÷ 1.0725 extracts net item value using the 7.25% nominal tax rate from `bb_tbl_tax_rate`.
- **Customer Points Accrual**: `bb_tbl_ticket_tender.tender_amount` × 2 determines points posted to `bb_tbl_customer_points` (3,500 rows accrued across 2,400 customers in `bb_tbl_customer`).
- **Average Ticket Amount**: SUM(`bb_tbl_ticket.total_amount`) ÷ COUNT(`bb_tbl_ticket.ticket_id`); baseline is $8.55 across 12,600 records.
- **Average Line Amount**: SUM(`bb_tbl_ticket_line.line_amount`) ÷ COUNT(`bb_tbl_ticket_line.ticket_line_id`); baseline is $5.33 across 20,210 records.

## Reporting Caveats

- `bb_tbl_ticket_tender` records 11,858 tenders totaling $101,589.50, reflecting a $6,178.50 variance against the 12,600 tickets ($107,768.00) in `bb_tbl_ticket`.
- Zero rows exist in `bb_tbl_ticket_discount`, `bb_tbl_modifier`, `bb_tbl_modifier_link`, and `bb_tbl_inventory_count`; promotional discounts and item modifications cannot be queried.
- Store migration export staging tables (`bb_bb01_ticket_export` through `bb_bb06_ticket_export`) contain 0 rows; all target data is consolidated directly into `bb_tbl_*`.
- Cross-store entity joins must use the 6 mapping rows in `bb_store_to_store_xref` to align `bb_tbl_store` records with unified store identities.