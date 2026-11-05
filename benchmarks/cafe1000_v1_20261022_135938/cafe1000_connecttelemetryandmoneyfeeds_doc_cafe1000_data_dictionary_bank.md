# Bank, Card Processor, and Settlement Feed Reference

As of 2026-08-01 08:00:00, the data store contains 1 bank account, 1 bank statement file, 480 gift cards, and 480 gift card transactions.

## Terminology

| Term | Definition |
| --- | --- |
| Bank Statement File | Ingestion record in `bank_statement_files` tracking electronic transmission files. |
| Card Settlement | Reconciled deposit link in `card_settlements` connecting merchant batches to cash accounts. |
| Processor Deposit | Payout record in `cardproc_deposits` reflecting net clearing from the card network. |
| Gift Card Transaction | Ledger record in `gift_card_transactions` recording card activation, reload, or spend. |

## Settlement Metric Formulas

- **Gift Card Ticket Average** = SUM(`amount`) ÷ COUNT(`id`) in `gift_card_transactions`. Evaluates to $18,225.00 ÷ 480 = $37.97 on 2026-08-01.
- **Net Batch Settlement** = SUM(`gross_amount`) − SUM(`fee_amount`) − SUM(`chargeback_amount`) from `cardproc_deposits` grouped by `batch_id`.
- **Card Fee Rate** = SUM(`fee_amount`) ÷ SUM(`transaction_amount`) from `cardproc_fees` joined to `cardproc_transactions`.
- **Chargeback Frequency** = COUNT(`id`) in `cardproc_chargebacks` ÷ COUNT(`id`) in `cardproc_transactions`.

## Reporting Caveats

- `bank_statement_files` has 1 row (dated 2026-07-31), but `bank_statement_lines` and `bank_transactions` contain 0 rows; automated cash reconciliation will return null detail.
- `cardproc_batches`, `cardproc_transactions`, `cardproc_fees`, `cardproc_chargebacks`, `cardproc_chargeback_events`, and `cardproc_deposits` contain 0 rows; processor merchant feeds have not posted.
- External feed tables `giftproc_activations` and `giftproc_redemptions` contain 0 rows; gift card reporting must query internal tables `gift_cards` (480 rows) and `gift_card_transactions` (480 rows).
- `receipt_payments` contains 0 rows despite 11 records in `receipts`, preventing store POS payments from joining to processor transaction feeds.