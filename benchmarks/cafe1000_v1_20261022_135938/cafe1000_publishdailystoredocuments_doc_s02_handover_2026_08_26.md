# Store s02 Shift Handover Reference Note

Store s02 operational summary as of simulation timestamp 2026-08-26 15:30:00 (America/Los_Angeles). 

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active or closed POS till period logged in `register_sessions` (474 chain-wide rows, window 2026-08-01 to 2026-08-26). |
| Drawer Reconciliation | Matching POS end-of-shift cash to counted currency logged in `cash_drawer_counts` and `register_reconciliations` (468 rows each). |
| Shift Assignment | Scheduled work block mapped in `shift_assignments` (1,577 rows) linked to `time_punches` (1,577 rows). |
| Comp Ratio | Value of comps/voids against gross register sales tracked daily in `rpt_shift_comp_ratio_daily`. |

## 2. Bespoke Metrics & Thresholds

- **Store s02 Ticket Volume**: 3,199 tickets aggregating to $36,540.45 gross revenue (mean ticket: $11.42) from table `pos_s02_tickets`.
- **Store s02 Item Attach**: 8,296 items sold across 3,199 tickets, averaging 2.59 items/ticket from `pos_s02_ticket_items` ($37,721.25 total value, $4.55 average line amount).
- **Store s02 Tender Settlement**: 3,091 tender records totaling $38,812.25 from `pos_s02_tenders` ($12.56 average tender amount).
- **Shift Comp Ratio Alert Threshold**: Flagged when shift comps exceed 2.0% of session net sales; corporate tracking logged 160 records totaling $4,106.21 in `rpt_shift_comp_ratio_daily`.
- **Drawer Variance Threshold**: Reconciled cash variance triggers manager escalation when absolute variance > $5.00 (`int_cash_variances` records 324 events totaling -$38.00).

## 3. Register & Shift Status Encodings

| Stored Value | Meaning | Counts Toward Shift Handover |
| --- | --- | --- |
| `05:30` | Opening shift template start time (`shift_templates`). | Yes |
| `13:00` | Midday handover / afternoon template start time (`shift_templates`). | Yes |
| `Z_REPORT` | End-of-day register closing report; 75 reports logged for Store s02 in `pos_s02_z_reports` (426 chain-wide in `pos_z_reports`). | Yes |
| `COMPLETED` | Fully balanced session reconciliation in `register_reconciliations`. | Yes |

## 4. Operational & Reporting Caveats

- Midday shift handovers at 15:30:00 must review open `register_sessions` before Z-report generation; POS batches export daily up to 2026-08-25.
- Store s02 register tenders ($38,812.25) exceed ticket subtotals ($36,540.45) due to multi-tender splits, tips, and tax lines.
- Tip pool distributions for s02 must reconcile against 208 chain-wide records in `tip_pools` ($35,947.77 total, $172.83 average pool).
- In-store loyalty scans for the day evaluate against 880 active accounts in `loyalty_members` through 2026-08-26.