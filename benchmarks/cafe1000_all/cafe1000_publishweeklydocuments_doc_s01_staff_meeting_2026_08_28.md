# Store s01 Staff Meeting Minutes - Week Ending 2026-08-28 18:00:00

Meeting minutes and operational directives for Store s01 covering barista shift scheduling, customization rules, espresso calibration, and support escalation protocols.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Shift Template | Standardized shift window spanning between opening (05:30) and midday handover (13:00). |
| Customization | Modifier applied to a base drink item across 4 modifier groups and 11 modifier options. |
| Dial-In | Grinder calibration target maintaining extraction time within the 15.0s to 38.0s range. |
| Service Escalation | Critical customer issue routed directly to management via customer support tickets. |

## 2. Bespoke Metrics

- **Modifier Attach Rate** = COUNT(`receipt_line_modifiers.modifier_option_id`) ÷ COUNT(`pos_s01_ticket_items.ticket_item_id`), tracking recipe customization across 9,204 store ticket items.
- **Dial-In Variance** = `grinder_calibrations.calibration_seconds` evaluated against tolerance boundaries (minimum 15.0, maximum 38.0).
- **Shift Comp Ratio** = SUM(`rpt_shift_comp_ratio_daily.comp_amount`) ÷ SUM(`rpt_shift_comp_ratio_daily.gross_sales`), benchmarked against historical store average of $25.91 across 176 daily summary rows.
- **POS Tender Discrepancy** = SUM(`pos_s01_tenders.amount`) − SUM(`pos_s01_tickets.total_amount`) across 3,376 store tenders and 3,475 store tickets.

## 3. Status Code Encodings

| Stored value | Meaning | Counts toward shift hours / sales |
| --- | --- | --- |
| `COMPLETED` | Fully worked shift punch or concluded training session | Yes |
| `ZREL` | Zero-revenue promotional or comped drink release | Counts toward inventory waste, not revenue |
| `VOID` | Cancelled ticket item before tender completion | No |
| `ESCALATED` | Customer complaint ticket flagged for priority store follow-up | Counts toward ticket escalation SLA |

## 4. Reporting Caveats

- Store s01 ticket data totals 3,475 tickets ($40,707.42 gross) and 81 Z-reports covering 2026-08-01 to 2026-08-27; shifts active at 2026-08-28 17:00:00 close on the subsequent business cycle.
- Drink customization training records reference 10 completions logged on 2026-08-07 across 5 courses; unverified baristas must not man solo espresso bars.
- Grinder calibrations outside 15.0–38.0 indicate uncalibrated equipment and invalidate morning dial-in logs.
- Daily register sessions total 81 Z-reports for store s01; missing evening reconcile batches require audit against `pos_s01_tenders` ($43,359.41).