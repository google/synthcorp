# Store s07 Daily Sales Flash Reference

Store s07 operational performance for the reporting window covering 2026-08-01 through 2026-08-10 across 20 Z-reports (`pos_s07_z_reports`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL | Z-Report Released net sales total published in the daily sales flash summary. |
| Sales Flash | Immediate end-of-day register snapshot capturing net sales and void counts. |
| Void Count | Total aborted ticket or line events logged prior to tender processing. |
| Tender Total | Gross collected funds including tax and tips recorded in `pos_s07_tenders`. |

## 2. Bespoke Metric Formulas

- **ZREL Net Sales**: Sum of settled sales excluding tax per flash release. Store s07 benchmark flash is $1,047.77 (Store network flash range: $858.73 to $1,485.68).
- **Void Count**: COUNT(`void_id`) from register void logs. Store s07 flash records exactly 0 voids.
- **Average Ticket**: SUM(`pos_s07_tickets.total_amount`) ÷ COUNT(`pos_s07_tickets.ticket_id`). Store s07 lifetime average ticket is $9.94 ($8,419.94 across 847 tickets).
- **Item Average**: SUM(`pos_s07_ticket_items.amount`) ÷ COUNT(`item_id`), tracking at $4.42 ($8,669.55 across 1,962 rows).

## 3. Status Code Encodings

| Stored value | Meaning | Counts toward ZREL |
| --- | --- | --- |
| `ZREL` | Released daily Z-report revenue total | Yes |
| `COMP` | Completed and tendered transaction | Yes |
| `VOID` | Voided line item or cancelled receipt | No |
| `REFUND` | Customer refund entry (16 network rows, $72.00) | No |

## 4. Reporting Caveats

- Store s07 flash reports $1,047.77 net sales and 0 voids; do not substitute with gross tenders ($9,011.23 across 821 rows, averaging $10.98), which include tax and tips.
- Ticket item totals ($8,669.55 across 1,962 rows) exceed ticket gross ($8,419.94) due to store-level item discounts.
- `pos_s07_z_reports` contains 20 reports spanning 2026-08-01 through 2026-08-10; do not treat each row as a single calendar date.
- Network-level staging table `int_voids_and_comps` lists 24 records with $0.00 gross value for the 2026-08-08 to 2026-08-10 interval.