# CFO Cash Bridge and Liquidity Position Reference

Liquidity operations across 1 company, 1 bank account, 20 stores, and 12 franchisees as of 2026-08-09 14:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Operating Cash Movement | Net daily cash impact across POS deposits, wholesale AR, AP disbursements, and third-party deliveries. |
| Working Capital Variance | Discrepancy between POS tender amounts and physical cash counted (`int_cash_variances`). |
| Card Settlement Bridge | Gateway batch gross minus processing fee withholdings credited to `bank_accounts`. |
| Third-Party Net Settlement | Payout from DoorDash/Uber Eats netting platform commissions, disputed orders, and delivery adjustments. |

## 2. Bespoke Metric Formulas & Thresholds

- **Total Bank Inflow**: SUM(`amount`) from `bank_transactions` (16 rows, gross $45,865.07, avg $2,866.57).
- **AP Cash Outflow**: SUM(`amount`) from `ap_payments` across 9 disbursements ($2,230.93 gross, avg $247.88).
- **Net Card Settlement Yield**: (`gross_amount` − `fee_amount`) from `cardproc_batches` (72 batches, gross $66,804.52) and `cardproc_fees` (72 rows, fee $2,628.00).
- **Cash Drawer Imbalance**: SUM(`variance_amount`) from `int_cash_variances` (18 rows, net -$1.00). Flag store if variance exceeds ±$5.00.
- **Third-Party Delivery Payout Bridge**: `dd_payouts` ($15,000.00 across 8 records) + `ue_settlements` ($11,500.00 across 8 records) minus adjustments (`dd_adjustments` -$40.40, `ue_disputes` -$42.60).
- **Franchise Invoiced Royalties**: SUM(`royalty_fee`) from `franchise_royalty_summary` across 12 franchisees ($61,440.00 gross).

## 3. Financial Encodings

| Stored value | Meaning | Cash Bridge Inclusion |
| --- | --- | --- |
| `ap_payments` | Settled vendor invoices (QBO bill payments) | Deduct from operating cash |
| `bank_transactions` | Direct bank statement ledger line items | Target reconciliation balance |
| `card_settlements` | Card batch merchant payouts (64 rows, $1,292.52) | Add to cash receipts |
| `refunds` | Counter refunds issued (16 rows, $72.00) | Deduct from gross receipts |

## 4. Reporting Caveats

- Bank transactions run from 2026-08-02 to 2026-08-09; statement records contain 51 lines totaling $112,703.83.
- AP bill runs are concentrated on 2026-08-07 with 9 payments; outstanding bills in `qbo_bill` total $34,355.12 across 128 records.
- Sandbox tables `sbx_cfo_cash_bridge` and `sbx_cfo_cash_bridge_v2` contain 0 rows; pull raw metrics from staging and internal integration marts.
- Loan schedule commitments (`loan_schedules`) show 2 principal/interest tranches totaling $15,000.00 maturing 2026-08-31.