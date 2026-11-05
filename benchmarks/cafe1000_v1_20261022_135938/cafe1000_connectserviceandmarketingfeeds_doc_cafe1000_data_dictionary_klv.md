# Klaviyo Marketing Automation Data Dictionary

Reference for marketing automation tables, loyalty cross-referencing, and metric triggers as of 2026-08-01 07:00:00.

## Terminology

| Term | Definition |
| --- | --- |
| Profile | Customer record in `klv_profiles` (800 rows), mapped 1:1 to `loyalty_members`. |
| List | Static audience container in `klv_lists` (3 configured lists). |
| Segment | Dynamic audience rule set defined in `klv_segments` (4 configured segments). |
| Metric | Event archetype defined in `klv_metrics` (6 tracking categories). |

## Bespoke Metric Formulas

- **Loyalty Match Rate** = COUNT(DISTINCT `klv_profiles.external_id`) ÷ COUNT(DISTINCT `loyalty_members.loyalty_member_id`). Benchmark is 1.0 (800 of 800 records matched).
- **Segment Penetration** = COUNT(`klv_segment_members.profile_id`) ÷ COUNT(`klv_profiles.profile_id`), grouped by `klv_segments.segment_id`.
- **Flow Trigger Volume** = COUNT(`klv_events.event_id`) evaluated where `klv_events.metric_id` matches `klv_flows.trigger_metric_id`.
- **Unsubscribe Rate** = COUNT(DISTINCT `klv_unsubscribes.profile_id`) ÷ COUNT(DISTINCT `klv_profiles.profile_id`).

## Reporting Caveats

- `klv_profiles` is populated with exactly 800 records corresponding to `loyalty_members`; the 1,200 `web_customers` and 1,200 `subscriptions` have not been synced into Klaviyo.
- Operational marketing tables `klv_campaigns`, `klv_campaign_messages`, `klv_flows`, `klv_flow_messages`, and `klv_events` currently contain 0 rows; historical send or interaction queries will return empty sets.
- `klv_list_members` and `klv_segment_members` contain 0 rows despite active definitions in `klv_lists` (3 rows) and `klv_segments` (4 rows).
- `klv_unsubscribes` contains 0 rows; exclusion joins against unsubscribed profiles do not remove any profiles from the 800 available contacts.