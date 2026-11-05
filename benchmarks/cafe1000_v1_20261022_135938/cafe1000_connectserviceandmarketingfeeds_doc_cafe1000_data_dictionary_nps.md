# NPS Survey Platform Data Dictionary

## Terminology

| Term | Definition |
| --- | --- |
| Promoter | Customer rating an NPS question 9 or 10 on the 0–10 scale in `nps_answers.numeric_value`. |
| Passive | Customer rating an NPS question 7 or 8 on the 0–10 scale in `nps_answers.numeric_value`. |
| Detractor | Customer rating an NPS question 0 through 6 on the 0–10 scale in `nps_answers.numeric_value`. |
| Theme | Sentiment-classified tagging topic defined in `nps_themes` (6 configured rows). |

## Metric Formulas

- **Net Promoter Score (NPS)** = `((COUNT(Promoters) - COUNT(Detractors)) / COUNT(Valid Responses)) * 100`, reading `nps_answers.numeric_value` for scale questions; range is -100 to +100.
- **Theme Tagging Rate** = `COUNT(DISTINCT nps_response_themes.response_id) / NULLIF(COUNT(nps_responses.id), 0)`, reading response associations against total survey responses.
- **Sentiment Polarity Ratio** = `COUNT(POSITIVE) / NULLIF(COUNT(NEGATIVE), 0)`, reading sentiment tags in `nps_themes` linked through `nps_response_themes.theme_id`.

## Encodings and Classifications

| Stored value | Meaning | Counts toward NPS |
| --- | --- | --- |
| `9`, `10` | Promoter rating tier | Yes (numerator and denominator) |
| `7`, `8` | Passive rating tier | Yes (denominator only) |
| `0` to `6` | Detractor rating tier | Yes (numerator and denominator) |
| `POSITIVE` | Positive sentiment category in `nps_themes` | No |
| `NEUTRAL` | Neutral sentiment category in `nps_themes` | No |
| `NEGATIVE` | Negative sentiment category in `nps_themes` | No |

## Reporting Caveats

- As of 2026-08-01 07:00:00, database state has 1 row in `nps_surveys`, 3 rows in `nps_questions`, 6 rows in `nps_themes`, and 0 rows across `nps_responses`, `nps_answers`, `nps_contacts`, `nps_distributions`, and `nps_response_themes`.
- NPS queries must filter strictly for rating question types using `nps_answers.numeric_value`; text feedback rows store in `nps_answers.text_value` and must be excluded.
- Passive ratings (`7`, `8`) must be omitted from the net numerator (`Promoters - Detractors`) but retained in total response denominators.
- Multiple theme tags can attach to a single response in `nps_response_themes`; queries aggregating response counts must use `COUNT(DISTINCT response_id)` to avoid Cartesian inflation.