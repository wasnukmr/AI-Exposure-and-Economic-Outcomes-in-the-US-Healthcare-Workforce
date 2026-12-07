# AI Exposure and Economic Outcomes in the U.S. Healthcare Workforce

ECON 3001 research project.

## Presentation demo
- [UC-themed showcase site](https://wasnukmr.github.io/AI-Exposure-and-Economic-Outcomes-in-the-US-Healthcare-Workforce/showcase/): plain-English explainer, data dictionary, interactive chart and team.
- [Launch the guided interactive demo](https://wasnukmr.github.io/AI-Exposure-and-Economic-Outcomes-in-the-US-Healthcare-Workforce/demo.html)
- Eleven chapters with keyboard controls, full-screen mode (where supported), reduced-motion option and embedded validated data. The demo is a snapshot of the current data; refresh it when the source data change.

## Interactive governance scenario
- [Risk and human oversight calculator](https://wasnukmr.github.io/AI-Exposure-and-Economic-Outcomes-in-the-US-Healthcare-Workforce/#risk) — scenario-based ordinal risk prioritization, specific failure modes, accountability, safeguards and illustrative review-time trade-off. Not a validated clinical risk assessment or deployment approval. Inspired by NIST AI RMF and WHO health AI ethics guidance; all default ratings and thresholds are project-created assumptions.

## Course-facing revision (December 2, 2026)
- [Instructor feedback revision: conventional OLS and variance diagnostics](reports/INSTRUCTOR_FEEDBACK_REVISION.md)
- [Interactive research website](https://wasnukmr.github.io/AI-Exposure-and-Economic-Outcomes-in-the-US-Healthcare-Workforce/)

## Historical analysis and source data
- [Revised project report](reports/FINAL_PROJECT.md)
- [Validated v2 data and models](data/processed/healthcare_workforce_v2.json)
- [Classification audit](data/reference/healthcare_soc_crosswalk_review.json)
- [BLS education, training, and projection extract](data/reference/bls_education_projections_2025.json)
- [Model validation and limitations](reports/MODEL_UPGRADE.md)

The stricter sample has **62 comparable occupations**: 50 unchanged-code matches and 12 official recodes. Two prior exact matches are excluded because their definitions changed. Eleven original occupations require additional mapping or aggregation assumptions.

Education controls substantially reduce the exposure-wage coefficient. Adding AIOE does not improve leave-one-occupation-out prediction over the corresponding education-based models. Findings are descriptive, not causal.

## Reproduction
`node scripts/reproduce_model.mjs`

Original workbooks and the historical exact-code export are retained. [Historical report](reports/BASELINE_EXACT_CODE_REPORT.md) and [original validation](reports/VALIDATION.md) document the prior 52-match baseline; use v2 for new analysis and the future website.

The website includes the instructor-feedback revision; the original reports and exports are retained as historical reproducibility records. Confirm the course rubric, group details, and exact API requirement before submission.
