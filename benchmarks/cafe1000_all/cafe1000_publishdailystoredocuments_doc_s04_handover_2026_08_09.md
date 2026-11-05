# Store s04 Shift Handover Reference Note

Operational snapshot at 2026-08-09 15:30:00 for Store s04 (`America/Los_Angeles`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active cash and POS drawer cycle tracked in `register_sessions` (162 total chain sessions). |
| Midday Handover | Operational transfer between morning (05:30) and afternoon (13:00) `shift_templates`. |
| Drawer Reconciliation | Matching physical count in `cash_drawer_counts` to expected total in `register_reconciliations`. |
| Z-Report | Final end-of-day register closure record in `pos_s04_z_reports` (16 historical reports through 2026-08-08). |

## 2. Bespoke Formulas & Thresholds

- **Net Drawer Sales** = `SUM(pos_s04_tickets.total_amount)`; Store s04 reflects 696 tickets totaling $6,782.78 (average ticket $9.75).
- **Cash Variance** = `cash_drawer_counts.counted_amount - register_reconciliations.expected_amount`; tracked across chain in `int_cash_variances` (18 records totaling $-1.00, average $-0.06).
- **Tender Coverage Ratio** = `pos_s04_tenders.amount ÷ pos_s04_tickets.total_amount`; s04 tender volume is 656 transactions totaling $7,132.89 (average $10.87).
- **Scheduled Labor Attainment** = `COUNT(time_punches.punch_id) ÷ COUNT(shift_assignments.assignment_id)`; across shifts spanning templates from 05:30 to 13:00.

## 3. Register Session Status Encodings

| Stored value | Meaning | Counts as closed |
| --- | --- | --- |
| `OPEN` | Active register session taking orders during midday trading. | No |
| `CLOSING` | Drawer pull initiated; pending `cash_drawer_counts` entry. | No |
| `CLOSED` | Balanced session; finalized into `register_reconciliations`. | Yes |

## 4. Reporting Caveats

- Midday handover queries run prior to night audit must read open sessions directly from `register_sessions`; `pos_s04_z_reports` only covers up to 2026-08-08 (16 runs).
- Item-level sales calculations rely on `pos_s04_ticket_items` (1,601 rows, $6,978.60 gross, average $4.36), which exclude uncommitted mid-shift voids.
- Tip settlements accumulate into `tip_pools` (72 chain batches, $11,127.99 total, average $154.56) and do not post to drawers until final close.
- All store hours and shift timestamps must be parsed using `America/Los_Angeles` local time.