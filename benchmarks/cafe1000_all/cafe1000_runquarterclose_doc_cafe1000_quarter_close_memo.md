# July 2026 Quarter-Close Memo Reference

## 1. Business Terminology

| Term | Definition |
| --- | --- |
| July Archival Cutoff | The close boundary for archiving July 2026 POS transactions into `receipts_archive_2026_07` (18,607 tickets). |
| Bean Barn Integration | Migration of 6 acquired stores (`bb_tbl_store`) via cross-reference table `bb_store_to_store_xref`. |
| Royalty Assessment | Monthly assessment across 12 franchisees stored in `tmp_royalty_recalc_july` and `ext_royalty_statements_july`. |
| Loyalty Tier Recalc | Quarterly status recalculation across all 880 member accounts in `tmp_loyalty_tier_recalc`. |

## 2. Bespoke Metrics & Thresholds

- **Archived Gross Revenue** = SUM(`receipts_archive_2026_07.gross_amount`); July close volume is 18,607 tickets totaling $164,867.00 (average ticket $8.86).
- **Integration Backfill Rate** = 1 - (COUNT(`wh_backfill_errors` [6 rows]) ÷ COUNT(`wh_backfill_queue` [126 rows])); threshold is ≥ 95.0% (actual: 95.24%).
- **Franchise Royalty Assessment Rate** = `royalty_amount` ÷ `gross_sales`; historical 36 records in `franchise_royalty_summary` total $188,220.00 ($5,228.33 average).
- **Reconciled Bank Balance** = SUM(`ext_bank_recon_july.amount`); certified July cash reconciliations equal $61,618.45 across 1 closed reconciliation file.

## 3. Status Encodings & System Flags

| Stored value | Meaning | Included in close reporting |
| --- | --- | --- |
| `ZREL` | Inactive or release-pending loyalty member | No |
| `bb_tbl_customer_merge_map` (100) | Successfully deduplicated Bean Barn customer mapping | Yes |
| `wh_backfill_errors` (6) | Migration backfill queue pipeline failure | No |
| `ext_tax_remittance_july` (1) | Finalized consolidated tax filing batch | Yes |

## 4. Reporting Caveats

- `receipts_archive_2026_07` spans 2026-07-02 to 2026-07-31 (18,607 tickets), but `fct_receipt_lines_2026_07` contains only 13,758 rows ($59,832.85) due to partition cutoff on 2026-07-09.
- Bean Barn migration staging holds 13,551 tickets ($119,380.50) in `bb_tbl_ticket_migrated_bak_20260822` and 1,705 tickets ($18,830.41) in `stg_bb_tickets`.
- All 12 franchise records in `ext_royalty_statements_july` and `tmp_royalty_recalc_july` reflect $0.00 pending the finalized August 26 royalty posting.
- Tax remittance calculations apply 4 tax rates across 5 tax jurisdictions, finalized under the single record in `ext_tax_remittance_july`.