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
