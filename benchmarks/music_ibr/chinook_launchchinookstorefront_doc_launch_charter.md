# Chinook Digital Media Storefront — Launch Charter & Catalog Specification

As of simulation timestamp `2026-08-01 00:00:00`, all 11 relational tables (`artist`, `album`, `genre`, `media_type`, `track`, `playlist`, `playlist_track`, `employee`, `customer`, `invoice`, `invoice_line`) hold `0` rows prior to initial data seeding.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Catalog hierarchy | `artist` -> `album` -> `track`, where each `track` references one `genre` and one `media_type`. |
| Curated launch playlist | Named grouping in `playlist` mapped many-to-many to `track` via `playlist_track`. |
| Support representative | A Calgary `Sales Support Agent` in `employee` linked to accounts via `customer.support_rep_id`. |
| Storefront order | One `invoice` header linked to one or more `invoice_line` rows and a single `customer`. |

## 2. Pricing & Org Invariants

- **Video track price**: `track.unit_price = 1.99` WHERE `media_type.name = 'Protected MPEG-4 video file'`.
- **Audio track price**: `track.unit_price = 0.99` across all 4 audio media types.
- **Line item total**: `SUM(invoice_line.unit_price * invoice_line.quantity)` per `invoice_id` equals `invoice.total`.
- **Headquarters headcount**: 8 total Calgary staff across 5 roles: 1 `General Manager`, 1 `Sales Manager`, 1 `IT Manager`, 3 `Sales Support Agent`, and 2 `IT Staff`.

## 3. Encodings & Role Rules

| Stored value / Role | Meaning | Eligible for `customer.support_rep_id` / Pricing |
| --- | --- | --- |
| `Protected MPEG-4 video file` | Video `media_type` | Priced at `1.99` |
| Audio media types (4 types) | Standard/protected audio formats | Priced at `0.99` |
| `Sales Support Agent` | Frontline sales staff (3 employees) | Yes |
| `General Manager` / `Sales Manager` | Executive & sales leadership (1 each) | No |
| `IT Manager` / `IT Staff` | Technical operations (1 and 2 staff) | No |

## 4. Reporting Caveats

- At `2026-08-01 00:00:00`, all 11 tables contain `0` rows; unguarded aggregations return `NULL` or `0`.
- Every `customer` row must link to one of the 3 `Sales Support Agent` rows via `customer.support_rep_id`.
- `playlist_track` permits the same `track_id` to appear in multiple curated launch playlists; deduplicate on `track_id` before counting catalog size.