# ECON 3001 — Instructor feedback revision

This is the course-facing model reporting revision. Historical exports are retained for reproducibility, not for presentation. The models use ordinary least squares and conventional standard errors; no adjusted R² or robust standard errors are reported here.

## Exposure and sources
AIOE (Felten, Raj and Seamans, 2021, https://doi.org/10.1002/smj.3286) links 10 AI applications with 52 O*NET abilities; the ability exposure scores are weighted by their importance and prevalence within each occupation, then standardized across occupations. We use the published six-digit occupational scores, not our own index. Higher values mean higher relative overlap, not a probability of automation. BLS May 2025 OEWS provides national occupation-level median wages and employment; BLS 2025–35 projections are forecasts, not AI-specific effects. O*NET 31.0 provides four importance ratings for 61 matched occupations. 73 exposure records; 62 comparable wage/employment records after code review.

## Diagnostic and conventional inference
OLS with conventional homoskedastic standard errors; studentized Breusch–Pagan LM diagnostic using squared residuals on the original regressors; chi-square reference; p < 0.05 indicates evidence of unequal error variance. Conventional standard errors may be unreliable where the test rejects. Failure to reject does not establish equal variance. All coefficients were checked against saved OLS estimates to within 0.000001. The studentized test uses an auxiliary regression of squared residuals on the original regressors.

| Model | R² | LM | df | p | Interpretation |
|---|---:|---:|---:|---:|---|
| exposure_only | 0.196 | 1.731 | 1 | 0.188 | Not detected at 5% |
| education_only | 0.749 | 13.639 | 5 | 0.018 | Evidence of unequal variance |
| exposure_education | 0.753 | 16.177 | 6 | 0.013 | Evidence of unequal variance |
| education_group | 0.759 | 14.471 | 6 | 0.025 | Evidence of unequal variance |
| exposure_education_group | 0.761 | 17.890 | 7 | 0.012 | Evidence of unequal variance |

### Exposure estimates
| Model | AIOE coefficient | Conventional SE |
|---|---:|---:|
| exposure_only | 0.453 | 0.118 |
| exposure_education | 0.078 | 0.082 |
| exposure_education_group | 0.048 | 0.085 |

## Work activities and the model
| O*NET activity | Correlation with AIOE | Correlation with log wages |
|---|---:|---:|
| Working with Computers | 0.550 | 0.181 |
| Analyzing Data or Information | 0.547 | 0.515 |
| Performing General Physical Activities | -0.763 | -0.226 |
| Assisting and Caring for Others | -0.042 | 0.271 |

The activity ratings contextualize differences in exposure; adding these four measures to education and occupational group increases held-out wage prediction error from 0.349 to 0.380. This is descriptive, not causal.

| Extension model | R² | LM | df | p | Interpretation |
|---|---:|---:|---:|---:|---|
| Education + group | 0.757 | 14.068 | 6 | 0.029 | Evidence of unequal variance |
| Education + group + exposure | 0.758 | 17.548 | 7 | 0.014 | Evidence of unequal variance |
| Education + group + activities | 0.770 | 23.553 | 10 | 0.009 | Evidence of unequal variance |
| Education + group + activities + exposure | 0.770 | 23.595 | 11 | 0.015 | Evidence of unequal variance |

Full conventional coefficients and diagnostics are embedded in the website's courseReporting data. The original validated data and historic analyses remain unchanged. The group should review interpretations before filming.


## Exploratory hypotheses and future research

These are post-analysis, testable explanations, not findings of causal mechanisms. They should be tested with independent data and prespecified tests.

### H1 · Nature of work
**AI capabilities align more closely with information-intensive tasks.**

Observed evidence: Computer use (+0.550) and information analysis (+0.547) correlate positively with exposure; physical activity correlates negatively (−0.763).

Proposed explanation: Digital information can be processed by software more directly than many physical care activities. The original index is also based on O*NET abilities, so some overlap with work-activity ratings may reflect related measurement constructs.

Proposed test: Compare task-level exposure and observed AI use within occupations using a newer, independently constructed exposure measure.

### H2 · Human capital
**Education and specialization may account for part of the wage association.**

Observed evidence: The exposure coefficient falls from 0.453 to 0.078 after education controls and to 0.048 after occupational-group controls.

Proposed explanation: Occupations requiring specialized knowledge, credentials and responsibility may command higher wages and involve more information-intensive work. This can produce a positive unadjusted association even without a wage effect from AI.

Proposed test: Add measures of licensing, experience and specialization, and compare wages within education groups. Check unequal error variance and sample sensitivity.

### H3 · Labor demand
**AI may change tasks without proportionately reducing employment.**

Observed evidence: Exposure has a weak correlation with employment levels (−0.073) and near-zero correlation with projected employment growth (+0.008).

Proposed explanation: AI assistance may release capacity, while patient demand, staffing needs and complementary human work sustain labor demand. Substitution and augmentation may also offset one another. Historical exposure and broad BLS forecasts cannot distinguish these mechanisms.

Proposed test: Link observed AI adoption to changes in employment, hours, vacancies and task allocation over time, while accounting for demand and workforce conditions.

### H4 · Model limitations
**Additional occupational characteristics may explain variation not captured by the models.**

Observed evidence: Adding four work-activity ratings increases held-out wage prediction error from 0.349 to 0.380; four of five baseline models exhibit unequal error variance.

Proposed explanation: A small occupational sample, correlated predictors, broad education categories and omitted wage determinants may limit predictive performance. These are possible explanations, not diagnosed causes of the variance problem.

Proposed test: Expand the comparable sample where defensible, examine residual plots and education-group patterns, and validate models on separate years or occupations.

## Future research roadmap

### Exposure versus implementation
Collect organization- or occupation-level evidence of AI adoption, use cases and frequency of use. Compare historical AIOE scores with current task-specific exposure measures.

Outcome: distinguish potential exposure from realized use.

### Employment, wages and hours over time
Build a consistent occupation-by-year panel using BLS data, harmonized occupation codes and inflation-adjusted wages. Link adoption timing where reliable and compare trends before and after adoption.

Outcome: test whether adoption is associated with changes in labor demand and compensation; causal interpretation requires a credible comparison design.

### Productivity, quality and oversight
Measure actual workflow time, output, error rates, review requirements and patient-care quality in selected AI-assisted workflows.

Outcome: estimate realized productivity and implementation costs, not assumed savings.

### Who benefits and under what conditions?
Compare effects by occupation, education, healthcare setting and workforce characteristics where data permit. Improve matching, test model assumptions and evaluate prediction on independent samples.

Outcome: identify differences in gains, transition costs and model reliability.
