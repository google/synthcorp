# Campaign Brief: Bean Barn Welcome Campaign

Operational state as of 2026-08-21 09:00:00. Details customer migration from Bean Barn to Roast & Ritual, email execution, and the 50-point welcome bonus incentive.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Migration Segment | Legacy Bean Barn profiles from `bb_tbl_customer` (2,400 rows) resolved via `bb_tbl_customer_merge_map` (100 rows). |
| Welcome Bonus | Exactly 50 points credited to `loyalty_point_ledger` upon a migrated customer's first Roast & Ritual visit. |
| Dedupe Candidate | Potential match identified across customer databases in `bb_customer_dedupe_candidates` (120 rows). |
| Dedupe Decision | Final resolution record stored in `bb_customer_dedupe_decisions` (120 rows). |

## 2. Bespoke Metrics & Formulas

- **Welcome Bonus Allocation** = 50 points credited to `loyalty_point_ledger.points` where `receipts.customer_id` matches `bb_tbl_customer_merge_map.customer_id` on first purchase.
- **Migration Activation Rate** = COUNT(DISTINCT `loyalty_point_ledger.member_id`) receiving the 50-point bonus ÷ COUNT(DISTINCT `bb_tbl_customer_merge_map.customer_id`).
- **Campaign Dispatch Volume** = COUNT(`campaign_sends.send_id`) across the 2 campaign records in `marketing_campaigns` (total volume: 1,700 sends).
- **First-Visit Qualifying Spend** = SUM(`receipts.grand_total`) for initial POS tickets where `receipts.customer_id` is in `bb_tbl_customer_merge_map`.

## 3. Status & Category Encodings

| Stored Value | Meaning | Counts Toward Campaign |
| --- | --- | --- |
| `ACTIVE` | Enrolled member in `loyalty_members` (880 total rows). | Yes |
| `MERGED` | Customer mapping resolved in `bb_tbl_customer_merge_map`. | Yes |
| `SENT` | Completed dispatch in `campaign_sends` (1,700 records). | Yes |
| `PENDING` | Unresolved customer record; excluded from bonus trigger. | No |

## 4. Reporting Caveats

- `bb_tbl_customer_merge_map` contains only 100 resolved records out of 2,400 `bb_tbl_customer` entries; unmapped legacy accounts cannot trigger the 50-point bonus.
- `fct_campaign_sends` in the warehouse layer has 0 rows; analysts must query raw `campaign_sends` (1,700 rows) or `klv_events` (1,600 rows).
- Marketing campaign logs span 2026-08-06 to 2026-08-21 09:00:00; activity queries must bound on this date window.
- The 50 welcome points must be awarded only on the member's first completed store receipt and must not accrue on subsequent visits.