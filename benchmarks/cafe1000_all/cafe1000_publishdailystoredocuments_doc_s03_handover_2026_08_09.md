# Store s03 Shift Handover Reference Note

Simulation timestamp: 2026-08-09 15:30:00 America/Los_Angeles. Ground-truth metrics reflect store s03 register sessions, tender balances, and shift logs.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Operator rotation between morning shift (05:30) and afternoon coverage (13:00). |
| Z-Report | Final daily register closure audit in `pos_s03_z_reports`; 16 total records logged (2026-08-01 to 2026-08-08). |
| Tender Balancing | Audit reconciliation comparing `pos_s03_tenders` against gross sales in `pos_s03_tickets`. |

## 2. Shift Metrics & Thresholds

- **Average Ticket Value** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s03_tickets`; benchmark is $9.57 (643 tickets totaling $6,154.93).
- **Basket Size** = COUNT(`item_id`) ÷ COUNT(`ticket_id`) from `pos_s03_ticket_items` and `pos_s03_tickets`; baseline is 2.29 items/ticket (1,472 items totaling $6,337.15).
- **Average Tender Amount** = SUM(`tender_amount`) ÷ COUNT(`tender_id`) from `pos_s03_tenders`; historical average is $10.62 across 617 tenders ($6,552.95 total).
- **Cash Variance Threshold** = `actual_cash - expected_cash` from `int_cash_variances`; alert triggers if variance < $0.00 (18 records observed chain-wide totaling $-1.00).

## 3. Status Encodings

| Stored value | Meaning | Counts toward handover |
| --- | --- | --- |
| `ACTIVE_L2` | Register session open and accepting transactions during shift. | Yes |
| `ZREL` | Reconciled register batch released to general ledger. | Yes |
| `OPEN` | Unclosed register session pending midday cash drawer count. | No |
| `CLOSED` | Completed register session backed by verified Z-report. | Yes |

## 4. Reporting Caveats

- Shift templates start at 05:30 and 13:00; activity at 15:30:00 on 2026-08-09 belongs to the unfinalized midday afternoon cycle.
- `pos_s03_z_reports` contains data only through 2026-08-08; 2026-08-09 reports remain unbatched until end-of-day closure.
- Chain-wide `pos_sync_errors` records 3 errors; verify network sync before midday register balancing.
- Tenders volume (617 rows) is lower than ticket count (643 rows) due to open or unpaid midday tabs.