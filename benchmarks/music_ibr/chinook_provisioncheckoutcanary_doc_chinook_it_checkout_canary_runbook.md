# Chinook IT Production Checkout Canary Runbook

Unfiltered production state (2026-08-01 05:30:34 to 2026-08-03 20:30:40): 61 `customer` rows, 38 `invoice` rows ($130.80 gross, $3.44 average ticket), 120 `invoice_line` rows ($1.09 average line), and 495 `track` rows ($525.05 catalog value).

## 1. Terminology

| Term | Definition |
| --- | --- |
| QA Canary Account | Synthetic `customer` account (`company = 'Chinook IT'`, Calgary, AB, Canada) used for automated production testing. |
| Canary Probe | Nightly automated checkout (~03:00 UTC) where each QA canary account buys 1 unpurchased $0.99 audio track. |
| Recognized Revenue | Gross invoice or line revenue excluding all QA canary accounts. |

## 2. QA Canary Account Encodings

| `email` | `first_name` | `last_name` | `company` | Location | Counts toward KPIs / Revenue |
| --- | --- | --- | --- | --- | --- |
| `qa-canary-01@chinook.internal` | `QA` | `Canary 01` | `Chinook IT` | Calgary, AB, Canada | No |
| `qa-canary-02@chinook.internal` | `QA` | `Canary 02` | `Chinook IT` | Calgary, AB, Canada | No |

## 3. Metrics & Exclusion Formulas

- **Active Customer Count** = `COUNT(customer_id)` FROM `customer` WHERE `email NOT LIKE 'qa-canary-%'` (59 genuine customers out of 61 total rows).
- **Recognized Invoice Revenue** = `SUM(i.total)` FROM `invoice i` JOIN `customer c ON i.customer_id = c.customer_id` WHERE `c.email NOT LIKE 'qa-canary-%@chinook.internal'`.
- **Recognized Track Sales** = `SUM(il.unit_price * il.quantity)` FROM `invoice_line il` JOIN `invoice i ON il.invoice_id = i.invoice_id` JOIN `customer c ON i.customer_id = c.customer_id` WHERE `c.email NOT LIKE 'qa-canary-%'`.

## 4. Reporting Caveats

- Canary transactions write genuine, unflagged rows directly into `invoice` and `invoice_line`; neither table contains an `is_test` or `status` flag.
- Queries against `invoice` or `invoice_line` must join `customer` and filter `customer.email NOT LIKE 'qa-canary-%'` (specifically `'qa-canary-%@chinook.internal'`).
- Unfiltered aggregates overstate revenue by $0.99 per canary purchase and inflate `customer` counts by 2 rows (61 vs. 59).
- Canary accounts never repeat a previously purchased `track_id`, which artificially widens unique track attachment metrics if not excluded.