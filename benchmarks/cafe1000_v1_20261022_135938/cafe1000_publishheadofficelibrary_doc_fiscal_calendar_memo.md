# Cafe1000 Fiscal Calendar & Accounting Close Guide

## 1. Terminology

| Term | Definition |
| --- | --- |
| Retail Week | Standard 7-day reporting block running Monday 00:00:00 through Sunday 23:59:59 store local time. |
| 4-4-5 Structure | 13-week fiscal quarter broken into two 4-week retail months followed by one 5-week retail month. |
| Soft Close | Month-end operational cutoff at Business Day +2 for store accruals and preliminary variance analysis. |
| Hard Close | Final general ledger close at Business Day +5 locking all journal entries. |

## 2. Close Schedule Formulas & Thresholds

- **Period Length** = 28 days for Month 1 and Month 2; 35 days for Month 3 within each 91-day fiscal quarter cycle.
- **Quarterly Budget Allocation** = SUM(`budget_lines.amount`) = $40,000.00 across 4 lines ($10,000.00 per quarter baseline across `gl_accounts`).
- **Payroll Accrual Cutoff** = Daily wages multiplied by calendar lag days between pay period ends (`pay_periods` window: 2026-08-17 to 2026-08-31) and retail month close.

## 3. Period Status Encodings

| Stored value | Meaning | Allows postings |
| --- | --- | --- |
| `OPEN` | Active fiscal month; standard operational and register feeds post normally. | Yes |
| `PRE_CLOSE` | Soft close active (Days +1 to +2); adjustments restricted to finance adjustments. | Yes |
| `CLOSED` | Hard close complete (Day +5); period locked against GL entries. | No |
| `AUDITED` | Finalized corporate financial record; permanently locked. | No |

## 4. Reporting Caveats

- `fiscal_calendar` currently contains 0 rows; queries requiring fiscal week or 4-4-5 period groupings must compute boundaries algorithmically.
- All 20 stores report in `America/Los_Angeles`; week-end truncation must evaluate against local midnight rather than UTC timestamps.
- Active pay schedule data in `pay_periods` (2 rows, 2026-08-17 through 2026-08-31) does not align directly with retail week-ending dates, requiring bi-weekly pro-rata splits.
- Budget targets exist as 1 record in `budgets` and 4 lines in `budget_lines` totaling $40,000.00 ($10,000.00 per quarterly cycle).