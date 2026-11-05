# Store s01 Operations Review - Week Ending 2026-08-07 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Throughput | Completed POS order volume; store s01 logged 782 tickets in `pos_s01_tickets`. |
| Net Sales | Total closed POS revenue excluding tax; network totaled $47,685.81 across 5,137 receipts. |
| Labor Hours | Worked shift durations recorded in `time_punches` (417 records network-wide). |
| Guest CSAT | Evaluated ratings captured via `survey_responses` (48 rows) and `zd_satisfaction_ratings` (126 rows). |

## 2. Bespoke Metric Formulas

- **Store Throughput** = COUNT(`ticket_id`) from `pos_s01_tickets`; store s01 executed 782 tickets (gross amount $7,388.30, average ticket $9.45).
- **Sales Variance** = (SUM(`net_sales`) - `budget_amount`) ÷ `budget_amount`; references `net_sales` ($47,685.81 net, $4,056.15 `tax_collected`) against `budget_lines` ($40,000.00 across 4 lines).
- **Labor Delivery** = COUNT(`punch_id`) from `time_punches` across active `shift_assignments` (417 shifts scheduled and punched).
- **Guest Satisfaction Rate** = Positive feedback responses ÷ COUNT(`rating`) in `zd_satisfaction_ratings` (126 logged ratings from 179 `zd_tickets`).

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Net Sales |
| --- | --- | --- |
| `receipt_payments` | Fully tendered transaction (5,111 records, $51,739.51 total). | Yes |
| `receipt_voids` | Voided line item or register cancellation (106 records). | No |
| `refunds` | Processed customer payment refund (8 records, $24.00 total). | No |

## 4. Reporting Caveats

- POS register reconciliations for s01 cover 2026-08-01 to 2026-08-06 across 18 `pos_s01_z_reports`; 2026-08-07 closed-day reporting finalizes post-18:00:00.
- Network sales figures evaluate the 2026-08-01 through 2026-08-07 window at 5,137 receipts, $47,685.81 net sales, and $4,056.15 tax collected.
- Guest satisfaction inputs reflect exactly 48 completed `survey_responses` across 8 `customer_surveys` alongside 126 `zd_satisfaction_ratings`.
- Shift staffing records show exact parity between 417 `shift_assignments`, 417 `time_punches`, and 417 `break_records`.