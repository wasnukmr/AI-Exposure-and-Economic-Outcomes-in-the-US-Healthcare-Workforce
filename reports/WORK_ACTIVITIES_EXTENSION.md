# O*NET work activities extension

Added four official O*NET 31.0 importance measures for 61 of the 62 baseline occupations. This adds explanatory variables, not independent occupations.

Source: https://www.onetcenter.org/dl_files/database/db_31_0_excel/Work%20Activities.xlsx

Computer use, analyzing information, physical activity and caring for others were selected as interpretable dimensions before fitting these models. Ratings run from 1 to 5 and are not shares of work time. Exact .00 codes only; suppressed ratings are omitted. Dates and source records are retained.

## Same-sample validation

All models below use the same complete-case sample, natural log median wages, education categories and occupational group. HC3 robust standard errors are included in the JSON. Leave-one-occupation-out error is verified using both explicit refits and the OLS leverage formula.

| Specification | N | Adjusted R² | LOOCV RMSE |
|---|---:|---:|---:|
| Education + group | 61 | 0.729 | 0.349 |
| Education + group + exposure | 61 | 0.726 | 0.354 |
| Education + group + activities | 61 | 0.724 | 0.380 |
| Education + group + activities + exposure | 61 | 0.719 | 0.389 |

## Boundaries

This exploratory comparison does not replace the original 62-occupation results. More predictors can overfit this small sample. Internal cross-validation is not an independent external validation, especially if future choices are informed by these results. Work ratings describe different collection dates, not a common pre-AI baseline. Neither association nor forecast establishes adoption or causal job displacement.

Not matched: Healthcare Support Workers, All Other. No new wage values were imputed.

## Reproduce

Install numpy, pandas and openpyxl. Run `python scripts/extend_work_activities.py --download` to fetch the pinned release, or omit `--download` to reproduce from the checked-in source extract. Original workbook SHA-256 is retained.

O*NET data attribution: O*NET 31.0 Database, U.S. Department of Labor, Employment and Training Administration, developed by the National Center for O*NET Development. Source data licensed under CC BY 4.0: https://www.onetcenter.org/license_db.html . This project filters and joins the original ratings.
