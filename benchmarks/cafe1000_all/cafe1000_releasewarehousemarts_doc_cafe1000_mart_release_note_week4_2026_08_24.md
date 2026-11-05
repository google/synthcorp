# Warehouse Mart Release Note: Week 4

Release documentation for core marts, downstream `wh_exposures` metadata, and executive reporting tables as of 2026-08-24 15:00:00.

## Terminology

| Term | Definition |
| --- | --- |
| `rpt_board_pack_monthly` | Published executive summary mart containing 18 consolidated monthly reporting rows. |
| `wh_exposures` | Data catalog registry mapping models to executive dashboards, operations portals, and feeds (5 rows). |
| `wh_model_registry` | Central warehouse registry cataloging 227 versioned transformation models. |
| `wh_backfill_queue` | Queue tracking historical mart recomputations; contains 126 tasks spanning 2026-07-18 to 2026-08-21. |
| `wh_backfill_errors` | Mart backfill failure log recording 6 failed runs between 2026-08-16 and 2026-08-21. |

## Bespoke Metrics

- **Board Pack Gross Revenue** = SUM(`Gross Revenue/Amount`) from `rpt_board_pack_monthly`; evaluates to $397,869.18 across 18 records with an average ticket of $22,103.84.
- **Pipeline Backfill Failure Rate** = COUNT(`wh_backfill_errors`) ÷ COUNT(`wh_backfill_queue`); evaluates to 6 ÷ 126 (4.76%).
- **Exposure Model Density** = COUNT(`wh_model_registry`) ÷ COUNT(`wh_exposures`); baseline is 227 models serving 5 cataloged downstream exposures (45.4 models/exposure).

## Status Encodings

| Stored Value | Meaning | Counts in Production Marts |
| --- | --- | --- |
| `ACTIVE` | Model or feed verified in `wh_model_registry` (227 total models). | Yes |
| `PUBLISHED` | Exposure metadata actively served in `wh_exposures` (5 cataloged entries). | Yes |
| `QUEUED` | Task pending execution in `wh_backfill_queue` (126 tasks). | No |
| `FAILED` | Errored backfill logged in `wh_backfill_errors` (6 entries). | No |

## Reporting Caveats

- `rpt_board_pack_monthly` contains 18 records spanning the operational window 2026-08-08 through 2026_08_17.
- Downstream consumer exposures cataloged in `wh_exposures` are strictly limited to 5 production endpoints covering executive dashboards, operations portals, and financial reconciliation feeds.
- 6 backfill errors logged between 2026-08-16 and 2026-08-21 in `wh_backfill_errors` require resolution before closing the monthly reporting lock.
- Mart pipelines feed from 19 registered sources (`wh_sources`) tested via 2,724 completed validation tests (`wh_test_results`).