# Store s04 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | POS Z-report net sales after promotional discounts and line voids. |
| Void Count | Sum of voided item and transaction events prior to register batch close. |
| Daily Sales Flash | Preliminary day-end summary extracted from POS register reconciliations. |
| Z-Report | Final register settlement record closing a physical register session. |

## 2. Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`pos_ticket_items_raw.amount`) − SUM(`pos_discounts_raw.amount`) − SUM(`pos_voids_raw.amount`); outputs $693.78 for store_id 4.
- **Void Count** = COUNT(`pos_voids_raw.id`) filtered by store; threshold is 0 for store_id 4 in the flash summary.
- **Average Ticket** = SUM(`gross_amount`) / COUNT(`id`) from `pos_s04_tickets`; evaluates to $10.63 ($914.29 across 86 tickets).
- **Tendered Revenue** = SUM(`amount`) from `pos_s04_tenders`; evaluates to $966.53 across 79 tender records.

## 3. Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Reconciled daily net sales released from closed Z-reports | Yes |
| `VOID` | Voided register line or ticket (31 in `receipt_voids`, 13 in `pos_voids_raw`) | No |
| `CLOSED` | Finalized register session (2 rows in `pos_s04_z_reports`) | Yes |

## 4. Reporting Caveats

- Store s04 tender gross ($966.53, 79 rows) exceeds ticket gross ($914.29, 86 rows) due to tip adjustments and sales tax collections.
- All store s04 Z-reports in `pos_s04_z_reports` are dated 2026-08-01; no closed Z-reports exist for 2026-08-02 as of 2026-08-02 15:30:00.
- All 8 flash stores report `void_count = 0` in the summary table despite 13 raw rows in `pos_voids_raw`.
- Store s04 raw items total $940.75 across 219 rows in `pos_s04_ticket_items`; do not query raw items directly for net flash revenue.