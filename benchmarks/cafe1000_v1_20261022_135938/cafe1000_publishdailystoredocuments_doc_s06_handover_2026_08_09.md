# Store s06 Shift Handover Reference Note

Midday operational baseline and register audit for Store s06 as of 2026-08-09 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Terminal operation window in `register_sessions` tracked from opening float to Z-report. |
| Z-Report | Final daily batch balancing logged in `pos_s06_z_reports` (16 completed batches through 2026-08-08). |
| Shift Template | Standardized shift blocks; opening coverage runs 05:30 to midday handover at 13:00. |
| Grinder Dial-in | Espresso calibration reading recorded in `grinder_calibrations` (valid range: 17.0–38.0). |

## Handover Metrics & Formulas

- **Store Ticket Average** = SUM(`pos_s06_tickets.amount`) ÷ COUNT(`pos_s06_tickets.ticket_id`). Actual: $9.35 across 644 tickets ($6,022.16 gross).
- **Tender Ticket Value** = SUM(`pos_s06_tenders.amount`) ÷ COUNT(`pos_s06_tenders.tender_id`). Actual: $10.28 across 619 tenders ($6,360.94 gross).
- **Item Average Price** = SUM(`pos_s06_ticket_items.amount`) ÷ COUNT(`pos_s06_ticket_items.item_id`). Actual: $4.38 across 1,417 items ($6,212.15 gross).
- **Dial-in Wastage Allowance** = Target variance evaluated from `rpt_dial_in_wastage_daily` during opening calibration before 06:00.

## Status Encodings

| Stored value | Meaning | Handover inclusion |
| --- | --- | --- |
| `ZREL` | Reconciled register batch matching drawer total to system sales. | Yes |
| `ACTIVE` | Register session currently open for floor transactions. | Yes |
| `SYNC_ERR` | POS transmission fault logged in `pos_sync_errors` (3 records chain-wide). | No |
| `VOID` | Cancelled pre-tender transaction line; reviewed via `rpt_void_rate_daily`. | No |

## Reporting Caveats

- Store s06 closed Z-reports total 16 batches; active midday 2026-08-09 sessions do not post to `pos_s06_z_reports` until end-of-day close.
- Scheduled midday staffing handovers follow `shift_templates` closing at 13:00; afternoon coverage punches track through 545 chain-wide shift records.
- Chain-wide cash drawer variance in `int_cash_variances` records $-1.00 net across 18 terminal reconciliations.
- Offline POS sync delays generate rows in `pos_sync_errors`; offline transactions post to local tables before synchronizing to central reporting.