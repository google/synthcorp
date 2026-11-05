# Store s01 Shift Handover Reference Note

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Terminal shift cycle logged in `register_sessions` (342 total chainwide records). |
| Drawer Count | Physical cash audit recorded in `cash_drawer_counts` at shift handover. |
| Z-Report | Closed register summary stored in `pos_s01_z_reports` (54 records through 2026-08-18). |
| Shift Template | Store roster blocks scheduled between 05:30 opening and 13:00 midday turnover. |

## 2. Bespoke Metric Formulas & Thresholds

- **Register Cash Variance** = `cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`; flag discrepancy if variance ≠ $0.00.
- **Store s01 Ticket Average** = SUM(`pos_s01_tickets.total_amount`) ÷ COUNT(`pos_s01_tickets.ticket_id`); s01 operational benchmark is $10.75 ($24,946.16 across 2,321 tickets).
- **Tender Settlement Rate** = SUM(`pos_s01_tenders.tender_amount`) ÷ SUM(`pos_s01_tickets.total_amount`); benchmarks tender capture ($26,579.83 settled across 2,250 rows).
- **Staffing Punch Compliance** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`); target is 1.00 match rate for scheduled labor coverage.

## 3. Status Encodings

| Stored value | Meaning | Counts toward shift totals |
| --- | --- | --- |
| `OPEN` | Active register session awaiting evening handover. | Yes |
| `CLOSED` | Finalized shift session reconciled at midday handover. | Yes |
| `RECONCILED` | Balanced drawer count matching tender totals in `register_reconciliations`. | Yes |
| `DISCREPANT` | Variance logged in `int_cash_variances`; requires store manager sign-off. | No |

## 4. Reporting Caveats

- Store s01 operational records use `America/Los_Angeles` local time; shifts roll at the 13:00 midday schedule boundary.
- `pos_s01_z_reports` covers 54 closed cycles through 2026-08-18; midday 2026-08-19 sessions remain active in `register_sessions`.
- The 253 chainwide transactions in `pos_voids_raw` must be excluded when reconciling net register revenue.
- `pos_s01_tenders` (2,250 transactions) does not match `pos_s01_tickets` (2,321 transactions) due to split tenders and non-tendered register voids.