Cohort replacement, historical validation and scenario-based forecasting

Sofiia Korotunenko • Sociology • December 2026 • English edition

## Introduction and research question

Religiosity is a multidimensional social phenomenon. Changes in religiosity may manifest themselves in beliefs, institutional ties and everyday behaviour. Declining attendance at religious services does not in itself demonstrate that people are ceasing to believe in God or belong to religious denominations. Assessing secularisation using a single indicator may therefore obscure divergent trends in other dimensions of religiosity. This study distinguishes three dimensions, each operationalised using a separate EVS/WVS question:

Believing — the subjective belief in the existence of God, measured as the proportion of respondents who answered the direct question about belief in God affirmatively. This captures one specific belief rather than spirituality in its entirety.

Belonging — affiliation with a religious community or institution, measured as the proportion of respondents reporting affiliation with any religious denomination. This indicator does not establish the intensity of personal faith or formal legal church membership.

Practice — the behavioural dimension, measured as the proportion of respondents attending religious services at least once a month. This criterion captures regular public religious practice but does not encompass all forms of private religious behaviour.

Germany was selected because of the long series of comparable EVS/WVS surveys, the opportunity to validate the forecast against a separate later wave, and the availability of official age-specific population projections from Destatis. The study aims to estimate what religiosity among German adults might look like in 2036 under a cohort replacement scenario. Research question: how do believing, belonging and practice differ across birth cohorts in 1997–2013, how accurately can these differences reproduce the observed levels in 2017–2018, and what conditional forecast ranges do they imply for 2036?

## Research hypotheses

The hypotheses were formulated after preliminary examination of the data and are therefore exploratory. We test differences between cohorts separately for each dimension. Directional expectations are assessed using the profiles of proportions and pairwise contrasts, rather than relying solely on the omnibus χ² test.

H1. The weighted proportion of respondents who believe in God is lower in later birth cohorts than in earlier ones. The expected contrast between older and younger cohorts (older minus younger) is positive.

H2. The weighted proportion of respondents affiliated with a religious denomination is lower in later birth cohorts than in earlier ones.

H3. The weighted proportion of respondents attending religious services at least monthly is lower in later birth cohorts than in earlier ones.

H4. The cohort replacement model estimated using 1997–2013 data has a lower mean absolute error (MAE) on the 2017–2018 holdout sample than a persistence baseline assuming unchanged national proportions.

## Main findings

| **Dimension** | **2017–2018, %** | **2036, baseline %** | **Scenario range, %** |
|---------------|------------------|----------------------|-----------------------|
| Believing     | 61.3             | 57.6                 | 48.5–66.5             |
| Belonging     | 64.4             | 67.0                 | 58.1–75.6             |
| Practice      | 19.3             | 16.2                 | 8.1–24.5              |

On the 2017–2018 holdout sample (N = 3,685), the main model, trained on 10,212 records, achieved an MAE of 1.29 percentage points (pp), compared with 2.78 pp for the baseline (an error reduction of approximately 53.5%). The central estimates for 2036 are 57.6% for believing, 67.0% for belonging and 16.2% for practice; extended scenario ranges are presented in the table. Relative to the test period, these correspond to changes of approximately −3.7, +2.6 and −3.2 pp, respectively. The increase in belonging is not interpreted as an established trend because the model systematically overestimated this dimension.

# 1. Data and methods

The study uses the harmonised EVS Trend File 1981–2017 v3.0.0 and WVS Trend File 1981–2022 v4.1 (Integrated Values Surveys). The unit of analysis is a respondent aged 18 or older. These are repeated cross-sectional surveys rather than panel observations of the same individuals. Data preceding German reunification were excluded because differences in territorial coverage and regional population proportions complicate comparisons.

| **Wave** | **Source** | **Initial N** | **After cleaning** | **Role** |
|----------|------------|---------------|--------------------|----------|
| 1997     | WVS        | 2026          | 2019               | Training |
| 1999     | EVS        | 2036          | 2034               | Training |
| 2006     | WVS        | 2064          | 2064               | Training |
| 2008     | EVS        | 2075          | 2051               | Training |
| 2013     | WVS        | 2046          | 2044               | Training |
| 2017     | EVS        | 2170          | 2157               | Test     |
| 2018     | WVS        | 1528          | 1528               | Test     |

## Operationalisation

| **Indicator / code**          | **1 — present**        | **0 — absent**                |
|-------------------------------|------------------------|-------------------------------|
| Believing / F050              | Yes                    | No                            |
| Believing 2006 / F063         | 3–10                   | 1–2                           |
| Belonging / F025              | Denomination (1–9)     | No denomination (0)           |
| Practice / F028               | At least monthly (1–3) | Less often or never (4–8)     |
| Importance of God / F063      | 6–10                   | 1–5                           |
| Importance of religion / A006 | Important (1–2)        | Not important (3–4)           |
| Religious identity / F034     | Religious (1)          | Non-religious / atheist (2–3) |

Survey year, birth year, age, sex, data source and weight were retained; selected additional demographic variables are also available. Cohorts are ten-year birth groups, with those born before 1940 grouped together. Missing responses are not coded as zero. Each indicator is analysed using its own valid responses.

# 2. Data quality and harmonisation

Of 10,247 training records, 35 (0.34%) were excluded: nine with incomplete demographic information in 1997/1999, 24 with zero weights and incomplete data in 2008, and two respondents aged 17 in 2013. SAV files were decoded using a custom algorithm; record counts were checked against file headers and national WVS reports. This does not constitute independent verification of every response.

| **Indicator** | **NA, % of all training records** |
|---------------|-----------------------------------|
| F050          | 24.902                            |
| F063          | 1.988                             |
| A006          | 1.263                             |
| F034          | 4.485                             |
| F025          | 1.087                             |
| F028          | 1.136                             |
| believing     | 5.151                             |

F050 is structurally missing in 2006: the 24.90% missingness across the training dataset includes responses to questions that were not asked. After substitution, missingness is 5.15% for believing, 1.09% for belonging and 1.14% for practice. All six harmonised indicators are available for 9,159 respondents (89.69%); complete-case analysis would exclude 1,053 individuals. We therefore use available valid responses separately for each indicator. Weighted missingness for believing ranges from 3.6% (before 1940) to 7.5% (1960–1969); the missing-data mechanism remains unknown.

## Substitution for F050 in 2006

Using 7,604 valid F050/F063 response pairs from four training waves, we compared every threshold from 2 to 10. The results averaged across waves are:

| **F063 threshold** | **Accuracy, %** | **Sensitivity, %** | **Specificity, %** |
|--------------------|-----------------|--------------------|--------------------|
| 2                  | 88.02           | 98.95              | 66.99              |
| 3                  | 91.54           | 96.49              | 82.03              |
| 4                  | 90.93           | 91.20              | 90.51              |
| 5                  | 88.22           | 85.68              | 93.24              |
| 6                  | 80.78           | 73.11              | 95.60              |

At a threshold of 6, classification accuracy was 80.78%, sensitivity 73.11% and specificity 95.60%. A threshold of 3 increases accuracy to 91.54% (+10.76 pp) and sensitivity to 96.49%, but reduces specificity to 82.03%. Thus, approximately 18% of respondents identified as non-believers by the direct question are classified as believers. Across cohorts, accuracy ranges from 87.6% to 93.6%, with bias in estimated proportions of +2.4–6.5 pp. In 2006, F063 ≥ 3 yields an estimated believing share of 60.09%, whereas probabilistic calibration yields 56.47%. We use the former to maintain consistent binary coding and exclude 2006 in the sensitivity analysis. The threshold for the separate importance-of-God indicator remains ≥ 6.

# 3. Weighting and uncertainty

In 1997, S017 equals 1 for all respondents, despite disproportionate representation of eastern Germany: 1,003 of 2,019 records (49.7%). Its estimated population share was 18.8%. Post-stratification (w = regional population share / regional sample share) produced weights of 0.378 for the East and 1.614 for the West. This is our approximate adjustment based on the population of all ages, not an official survey weight; the treatment of Berlin and exact proportions among adults aged 18+ remain unresolved. The precise primary source for the 18.8% estimate should be documented before publication; this adjustment is a working assumption subjected to sensitivity analysis. S017 was applied in the other waves.

Weighted proportion: p = Σ(wᵢxᵢ)/Σwᵢ. Effective sample size: Nₑff = (Σwᵢ)²/Σwᵢ². The 95% Wilson intervals were calculated using Nₑff for valid responses. They account for unequal weights but not the full survey design. Omnibus tests use an approximate χ² statistic based on effective counts and Cramér’s V; pairwise differences use a normal approximation. The Holm correction was applied to 30 omnibus tests for Model B (six indicators × five waves), and separately within each wave and indicator for pairwise tests.

## Sensitivity to weights

| **Specification**        | **Believing, %** | **Belonging, %** | **Practice, %** | **MAE, pp** |
|--------------------------|------------------|------------------|-----------------|-------------|
| Main weights             | 62.4             | 67.9             | 20.5            | 2.16        |
| Unadjusted S017          | 59.8             | 65.0             | 19.6            | 4.41        |
| Unweighted               | 50.9             | 53.9             | 16.4            | 10.20       |
| East 15%                 | 62.7             | 68.2             | 20.6            | 2.07        |
| East 22%                 | 62.1             | 67.6             | 20.4            | 2.38        |
| 99th percentile trimming | 62.2             | 67.7             | 20.3            | 2.20        |

The proportions in the table are model estimates conditional on the fixed composition of the 2013 validation sample; MAE refers to internal validation in 2008/2013. Moderate changes to weights alter estimates by no more than 0.35 pp; removing weights altogether has a much larger effect. We retain the main weights rather than selecting them to minimise forecast error.

## Unequal cohort sample sizes

| **Cohort**  | **N** | **Nₑff believing** | **95% CI believing, %** |
|-------------|-------|--------------------|-------------------------|
| Before 1940 | 2109  | 1246               | 74.7–79.4               |
| 1940-1949   | 1569  | 926                | 66.4–72.3               |
| 1950-1959   | 1896  | 1106               | 57.6–63.4               |
| 1960-1969   | 2179  | 1348               | 59.4–64.6               |
| 1970-1979   | 1450  | 825                | 56.0–62.7               |
| 1980-1989   | 840   | 453                | 48.8–58.0               |
| 1990-1999   | 169   | 86                 | 46.3–66.7               |

The 1960–1969 cohort includes 2,179 observations across five waves, whereas the 1990–1999 cohort includes 169 across two waves (24 in 2008 and 145 in 2013). For believing, the latter has an effective N of approximately 86; its interval is 20.4 pp wide, compared with 5.2 pp for the 1960–1969 cohort. By 2013, only some people born in the 1990s had reached age 18, so the estimate does not fully represent the entire ten-year cohort. We retain separate groups in descriptive analysis but use a pooled estimate for 1980–1999 when extrapolating.

# 4. Historical trends and cohort differences

<img src="report_assets/media/image1.png" style="width:6.65in;height:2.51482in" />

*Figure 1. Weighted historical estimates and approximate 95% confidence intervals. Believing in 2006 uses F063 ≥ 3.*

<img src="report_assets/media/image2.png" style="width:6.65in;height:2.51704in" />

*Figure 2. Weighted percentages by birth cohort and survey wave. A dash denotes an unavailable group.*

Between 1997 and 2013, the weighted share of believers changed from 65.7% to 65.0% (−0.7 pp), religious affiliation from 67.5% to 68.8% (+1.3 pp), and regular practice from 21.6% to 19.5% (−2.1 pp). Intermediate waves show considerable variation: belonging was 76.3% in 1999, 57.7% in 2006 and 72.2% in 2008. The difference between the maximum and minimum is 18.6 pp. For practice, the corresponding range is 11.2 pp (30.1% in 1999 and 18.9% in 2006). Thus, the data do not show a monotonic decline; the reason for the low 2006 estimates remains unidentified. These findings motivate the use of cohort replacement but do not in themselves establish its superiority over a linear model.

# 5. Testing hypotheses H1–H3

## Additional indicators of religiosity

| **Year** | **Importance of God, %** | **Importance of religion, %** | **Self-identification, %** |
|----------|--------------------------|-------------------------------|----------------------------|
| 1997     | 47.8                     | 34.2                          | 58.3                       |
| 1999     | 47.4                     | 34.9                          | 55.8                       |
| 2006     | 39.3                     | 33.9                          | 42.9                       |
| 2008     | 47.0                     | 35.1                          | 49.2                       |
| 2013     | 49.8                     | 38.2                          | 50.8                       |

Between 1997 and 2013, the importance of God changed from 47.8% to 49.8% (+2.0 pp) and the importance of religion from 34.2% to 38.2% (+4.0 pp), whereas religious self-identification declined from 58.3% to 50.8% (−7.5 pp). These are descriptive changes between the first and last waves, not estimates of statistically significant trends. Their divergent directions justify operationalising the dimensions of religiosity separately.

## Omnibus tests of cohort differences

| **Year** | **Believing: p Holm** | **Belonging: p Holm** | **Practice: p Holm** |
|----------|-----------------------|-----------------------|----------------------|
| 1997     | \<0.001               | \<0.001               | 0.0044               |
| 1999     | \<0.001               | \<0.001               | \<0.001              |
| 2006     | 0.0185                | 0.0102                | \<0.001              |
| 2008     | \<0.001               | 0.0044                | \<0.001              |
| 2013     | 0.0044                | 0.3158                | 0.0688               |

## H1. Younger cohorts are less likely to believe in God

The omnibus test identifies an association between cohort and belief in all five waves after Holm correction (p ≤ 0.0185; Cramér’s V = 0.10–0.20). In 2013, 75.9% of those born in 1940–1949 believed in God, compared with 51.9% of those born in 1980–1989; the contrast is +24.0 pp (95% CI: 12.8–35.2; Holm-adjusted p = 0.0005). Conclusion: H1 is supported by the overall generational profile and the specific contrast. The χ² test does not test monotonicity, and the difference is not evidence of a causal cohort effect.

## H2. Younger cohorts are less likely to belong to religious denominations

Overall heterogeneity is significant in four of the five waves, but not in 2013 (Holm-adjusted p = 0.3158; Cramér’s V = 0.088). In 2013, 71.3% of those born in 1940–1949 belonged to a denomination, compared with 68.9% of those born in 1980–1989; the contrast is +2.4 pp (95% CI: −8.5 to 13.3; Holm-adjusted p = 1.000). The interval includes both negative and positive differences. H2 receives no convincing support: the overall association in previous waves does not establish a directional decline among younger cohorts.

## H3. Younger cohorts practise religion less frequently

Overall cohort differences are significant in 1997–2008 after Holm correction, but not in 2013 (p = 0.0688). Cramér’s V ranges from 0.12 to 0.24. In 2013, regular practice was reported by 25.3% of the 1940–1949 cohort and 10.5% of the 1980–1989 cohort; the contrast is +14.8 pp (95% CI: 5.8–23.7; Holm-adjusted p = 0.0245). The confidence interval for the difference is not adjusted for multiple comparisons; the pairwise result is exploratory, particularly given the non-significant 2013 omnibus test. H3 receives partial support.

## Additional assessment of within-cohort stability

Comparing proportions across waves using approximate χ² tests with Holm correction across 21 tests revealed heterogeneity in 1/7 cohorts for believing, 5/7 for belonging and 1/7 for practice. The stability assumption receives the weakest support for belonging. Non-significant tests do not establish stability, especially with small sample sizes.

# 6. Model and historical validation (H4)

Cohort replacement model: for each cohort c, p꜀ is calculated as the weighted proportion of valid responses across all training waves. The aggregate forecast is Rₜ = Σ q꜀,ₜ × p꜀, where q is the cohort’s share of the adult population. For new adult cohorts, the pooled weighted estimate for those born in 1980–1999 is used. Model A excludes 2006 (N = 8,148), whereas Model B includes it (N = 10,212); all other rules are identical.

| **Validation**           | **MAE A** | **MAE B** | **Baseline A / B** |
|--------------------------|-----------|-----------|--------------------|
| 2008 and 2013 (internal) | 2.35      | 2.16      | 4.02 / 4.46        |
| EVS 2017                 | 2.70      | 1.94      | 2.22               |
| WVS 2018                 | 3.12      | 1.85      | 3.37               |
| EVS/WVS 2017–2018        | 2.57      | 1.29      | 2.78               |

MAE is the mean absolute error in percentage points. The baseline assumes that the last available national estimate remains unchanged. Internal validation uses only preceding waves for training. Model B was selected after internal validation, before examining the 2017–2018 responses. The back-cast uses frozen parameters and the observed cohort composition among valid test responses. Weights for the two test sources were normalised to equal total contributions before excluding missing responses.

<img src="report_assets/media/image3.png" style="width:6.65in;height:2.43521in" />

*Figure 3. Held-out EVS/WVS estimates versus the two frozen cohort models.*

| **Dimension** | **Observed, %** | **Model B forecast, %** | **Model B error, pp** |
|---------------|-----------------|-------------------------|-----------------------|
| Believing     | 61.3            | 61.5                    | +0.22                 |
| Belonging     | 64.4            | 67.6                    | +3.23                 |
| Practice      | 19.3            | 19.8                    | +0.43                 |

H4 is supported at the aggregate MAE level: 1.29 pp for B, compared with 2.57 for A and 2.78 for the baseline. Model B reduces error relative to the baseline by approximately 53.5%. Its predictions differ from observed values by +0.22 pp for believing, +3.23 for belonging and +0.43 for practice. For practice, the baseline produces a smaller error (approximately 0.22 pp). Thus, the model's advantage concerns the average across the three dimensions rather than each dimension individually. Validation is conditional on the known cohort composition of the test sample.

# 7. Additional robustness checks

## Cohort-level accuracy

An aggregate MAE of 1.29 pp may conceal offsetting errors in opposite directions. We therefore summarised the saved cohort-level back-cast results. Across the seven historically observed cohorts, the unweighted mean absolute error across cohorts is 2.61 pp for believing, 3.38 for belonging and 2.69 for practice. The 2000–2009 cohort was excluded from this additional average because it contains only one respondent in the test sample. It cannot be considered a validation of the forecast for an entire future generation.

| **Cohort**  | **Believing** | **Belonging** | **Practice** |
|-------------|---------------|---------------|--------------|
| Before 1940 | +3.6          | +6.8          | +3.7         |
| 1940-1949   | +4.4          | +1.7          | +2.4         |
| 1950-1959   | -0.8          | +3.2          | +1.0         |
| 1960-1969   | +1.3          | +3.8          | +0.4         |
| 1970-1979   | -3.1          | +2.4          | -2.8         |
| 1980-1989   | -3.3          | +5.0          | -3.9         |
| 1990-1999   | +1.9          | +0.7          | +4.8         |

The table reports predicted minus observed values in percentage points. Belonging is overestimated in all seven historical cohorts. This is an important limitation even though aggregate MAE is low.

## Effect of including 2006 on the forecast

| **Dimension** | **Without 2006, %** | **With 2006, %** |
|---------------|---------------------|------------------|
| Believing     | 57.9                | 57.6             |
| Belonging     | 69.9                | 67.0             |
| Practice      | 16.4                | 16.2             |

Excluding 2006 increases the 2036 forecast for belonging from 67.0% to 69.9% (+2.9 pp), believing from 57.6% to 57.9% (+0.3 pp), and practice from 16.2% to 16.4% (+0.2 pp). Model B also has a lower MAE across the two internal validation exercises (2.16 versus 2.35 pp) and on the holdout sample (1.29 versus 2.57 pp). This supports its use but does not establish that the 2006 measurements are free from error.

## Comparison of EVS and WVS

| **Dimension** | **EVS-only 2036, %** | **WVS-only 2036, %** | **Combined model, %** |
|---------------|----------------------|----------------------|-----------------------|
| Believing     | 57.8                 | 57.5                 | 57.6                  |
| Belonging     | 72.3                 | 63.8                 | 67.0                  |
| Practice      | 18.0                 | 15.5                 | 16.2                  |

The largest difference between sources concerns belonging (8.4 pp). In the 2017–2018 test, the difference between EVS and WVS for this dimension is approximately 1 pp. We therefore do not introduce a constant source-specific adjustment. Historical EVS/WVS waves were conducted in different years, so the discrepancies cannot be attributed unambiguously to methodology. Full standardisation by sex and education and a verbatim comparison of all questionnaires were not undertaken.

# 8. Demographic component and the 2036 forecast

Destatis, GENESIS-Online 12421-0002, 16th coordinated population projection. We selected 31 December 2036, both sexes, ages 18+, and scenario V2 (G2L2W2). Birth year = 2036 − age at the end of the year. Population counts by age were converted into shares for nine cohorts, summing to 1. The two new adult cohorts together represent 24.54% of the population aged 18+.

<img src="report_assets/media/image4.png" style="width:6.65in;height:2.59729in" />

*Figure 4. Projected adult population composition, Destatis V2. Gold bars mark extrapolated cohorts.*

For all 27 Destatis scenarios, weighting was repeated while keeping cohort parameters fixed. The range of central estimates is only 0.15 pp for believing, 0.02 for belonging and 0.12 for practice. This does not mean that migration has no effect on religiosity: the model incorporates it only through age composition, not through migrants’ religious beliefs.

## Reproducibility of the central forecast

| **Age in 2036** | **Share of adults, %** | **Believing, %** | **Belonging, %** | **Practice, %** |
|-----------------|------------------------|------------------|------------------|-----------------|
| 97+             | 0.2                    | 77.2             | 78.6             | 35.8            |
| 87–96           | 3.0                    | 69.4             | 69.2             | 26.2            |
| 77–86           | 10.0                   | 60.5             | 64.1             | 20.5            |
| 67–76           | 16.5                   | 62.0             | 64.6             | 19.2            |
| 57–66           | 14.2                   | 59.4             | 67.6             | 15.7            |
| 47–56           | 16.1                   | 53.4             | 66.7             | 12.3            |
| 37–46           | 15.4                   | 56.8             | 70.1             | 17.3            |
| 27–36           | 13.4                   | 53.9             | 67.1             | 13.0            |
| 18–26           | 11.1                   | 53.9             | 67.1             | 13.0            |

In Excel, the calculation can be checked using SUMPRODUCT(population shares, religiosity shares by cohort), with both sets of shares expressed as percentages. Unrounded data yield 57.5653%, 66.9503% and 16.1614%. Checking the arithmetic does not replace verification of the underlying parameters against the microdata.

# 9. Age-specific forecasts with ranges

Sampling uncertainty was estimated using 20,000 Monte Carlo simulations (seed 2036) from beta distributions Beta(p × Nₑff + 0.5; (1 − p) × Nₑff + 0.5). For new cohorts, shared simulated values weighted by the two youngest historical cohorts were used; this preserves dependence between their forecasts. The 2.5th and 97.5th percentiles define an approximate conditional interval.

<img src="report_assets/media/image5.png" style="width:6.65in;height:2.85201in" />

*Figure 5. Projected religiosity by age group in 2036: points and connected lines show baseline estimates; vertical bars show scenario ranges. Grey shading marks extrapolated cohorts.*

| **Age in 2036** | **Believing, %** | **Belonging, %** | **Practice, %** |
|-----------------|------------------|------------------|-----------------|
| 97+             | 69.8–84.4        | 71.3–85.7        | 28.2–43.4       |
| 87–96           | 61.4–77.3        | 61.2–77.0        | 18.5–34.1       |
| 77–86           | 52.7–68.4        | 56.3–71.8        | 13.2–27.9       |
| 67–76           | 54.5–69.6        | 57.1–72.0        | 12.2–26.3       |
| 57–66           | 51.0–67.6        | 59.4–75.6        | 8.4–23.2        |
| 47–56           | 43.9–63.1        | 57.2–75.8        | 4.5–20.5        |
| 37–46           | 41.2–71.9        | 55.1–83.8        | 5.6–31.3        |
| 27–36\*         | 39.7–68.1        | 53.0–81.0        | 0.4–25.9        |
| 18–26\*         | 39.7–68.1        | 53.0–81.0        | 0.4–25.9        |

\* Extrapolated cohorts. For observed cohorts, the simulated bounds are extended by ±5 pp, and for new cohorts by ±10 pp (clipped to 0–100%). This is an illustrative scenario stress test, not an empirically established rate of change. The width of the ranges does not determine the probability of the future outcome.

# 10. National forecast and assessment of reliability

<img src="report_assets/media/image6.png" style="width:6.65in;height:2.00622in" />

*Figure 6. National forecast: dot = baseline, thick line = approximate sampling interval, thin line = extended scenario range.*

| **Dimension** | **Baseline, %** | **95% simulation interval, %** | **Scenario range, %** |
|---------------|-----------------|--------------------------------|-----------------------|
| Believing     | 57.6            | 54.8–60.2                      | 48.5–66.5             |
| Belonging     | 67.0            | 64.3–69.3                      | 58.1–75.6             |
| Practice      | 16.2            | 14.4–18.3                      | 8.1–24.5              |

The national scenario bounds were obtained as the minimum 2.5th percentile and maximum 97.5th percentile across 27 demographic variants under uniformly low and high social-change scenarios. The ranges are 18.0 pp wide for believing, 17.5 for belonging and 16.4 for practice; the corresponding conditional simulation intervals are only 5.4, 5.0 and 3.9 pp wide. The difference reflects the additional scenario assumptions. The bounds do not automatically encompass every source of error, including proxy measurement and methodological differences between EVS and WVS.

## Assessment of the reliability of findings

| **Finding**                    | **Assessment**       | **Evidence / limitation**                            |
|--------------------------------|----------------------|------------------------------------------------------|
| Cohort differences in belief   | Relatively high      | 5/5 significant waves; not a causal effect           |
| Cohort differences in practice | Moderate             | 4/5 waves after Holm correction                      |
| Stability of belonging         | Low                  | 5/7 cohorts heterogeneous; back-cast overestimates   |
| Advantage of Model B           | Preliminary support  | Lower MAE in three test subsets, but only one period |
| Forecast for new cohorts       | Low                  | Extrapolation; no adult observations in training     |
| Demographic sensitivity        | Low within the model | 27 scenarios, fixed religiosity parameters           |

Reliability here refers to a qualitative assessment of the evidence, not the probability that a forecast is correct.

# 11. Limitations, conclusions and reproducibility

## Methodological limitations

11.1. Identification of age, period and cohort effects. Age = observation year − birth year. Because of this dependence, the model cannot fully disentangle age, cohort and period effects. For example, the 2013 contrast in belief between the 1940–1949 and 1980–1989 cohorts (24.0 pp) may reflect both differences in socialisation and changes over the life course. Repeated cross-sectional surveys do not observe the same individuals. The results therefore describe associations rather than a pure cohort effect; the forecast is conditional on cohort stability.

11.2. Stability of religiosity and cohort composition. After Holm correction, heterogeneity across waves was identified in five of seven cohorts for belonging and one of seven for each of the other dimensions. This directly limits the model's central assumption; non-significant tests do not establish stability. Selective mortality, migration and changing life circumstances may alter cohort composition even if individual beliefs remain unchanged. Potential within-cohort changes are incorporated through scenarios but are not estimated causally.

11.3. Proxy measurement of believing in 2006. F050 was not asked. Threshold coding of F063 ≥ 3 achieves 91.54% agreement, but specificity of 82.03% and cohort-level bias of +2.4–6.5 pp indicate incomplete equivalence. Validation was performed using other years, so transferring this relationship to 2006 requires an assumption of stability. The intervals do not separately incorporate proxy measurement error; the model excluding 2006 is a sensitivity check rather than a correction for all measurement error.

11.4. Atypical 2006 estimates and EVS/WVS differences. Religious affiliation in 2006 (57.7%) is approximately 16.5 pp below the average of the neighbouring waves. The reason remains unknown. The belonging forecast based on EVS alone is 72.3%, compared with 63.8% using WVS alone. Because survey years, questionnaires and sampling designs differ, source effects cannot be unambiguously separated from temporal changes. During the test period, the difference in belonging between sources is approximately 1 pp, so no fixed adjustment is introduced. A complete verbatim comparison of questionnaires and demographic standardisation were not performed.

11.5. Statistical weights and representativeness. In 1997, the East accounts for 49.7% of records, whereas the estimated population share used is 18.8%. Custom weights of 0.378 and 1.614 adjust only regional composition, not age, education or sex within regions; the source and age coverage of the proportions require clarification. Moderate alternatives change aggregate estimates conditional on the fixed 2013 composition by no more than 0.35 pp, but this does not establish full representativeness. Unequal weights reduce effective N, notably to approximately 915 in 2013 compared with an actual N of 2,044.

11.6. Missing responses and data cleaning. After harmonisation, believing has 5.15% missing values, and 10.31% of respondents are missing at least one of the six indicators. Missingness varies between cohorts. Available-case analysis retains more information but may produce bias if the likelihood of responding is associated with religiosity. The cohort-level assessment does not establish the missing-data mechanism; no imputation was performed. The custom SAV decoder was checked against record counts but not through independent record-by-record comparison of all responses.

11.7. Small and incomplete cohorts. For those born in 1990–1999, we have 169 observations across two waves; effective N for believing is 86. The interval of 46.3–66.7% is considerably wider than those for older cohorts. Part of this generation had not reached adulthood by the end of the training period. Pooling those born in 1980–1999 for extrapolation reduces estimate instability but may obscure changes between decades. Partial pooling was not applied.

11.8. Extrapolation to new adults. The 2000–2009 and 2010–2018 cohorts account for 24.54% of the projected adult population in 2036. Their identical central estimates are assumptions derived from the two youngest historical cohorts rather than observations. The 2000–2009 cohort is represented by only one respondent in the 2017–2018 test, so the back-cast does not validate forecasts for these generations. Extending the intervals by ±10 pp reflects this uncertainty only through scenarios.

11.9. Statistical inference. Wilson intervals, χ² and pairwise tests rely on Kish's effective N rather than complete information about strata and primary sampling units. The reported p-values and intervals are therefore approximate; Holm correction controls multiplicity only within the specified families of tests. Exploratory hypotheses and selected contrasts require cautious interpretation. Monte Carlo simulation does not eliminate systematic measurement error either.

11.10. Limits of historical validation. The MAE of 1.29 pp was obtained across three aggregate indicators conditional on the known cohort composition of the test sample. Across historical cohorts, mean absolute errors by dimension range from 2.61 to 3.38 pp; belonging is overestimated in all seven. The test horizon of four to five years after 2013 is considerably shorter than the 23 years to 2036. Short-term accuracy therefore does not establish long-term forecast accuracy. Independent historical demographic composition was not used in the back-cast.

11.11. Demographic and scenario assumptions. Across 27 Destatis variants, the range of central forecasts is 0.02–0.15 pp, but this finding is conditional on unchanged cohort parameters. The model does not separately estimate migrants’ religiosity, selective mortality or future social events. The ±5 and ±10 pp bounds are illustrative stress scenarios rather than estimated probabilistic bounds. Even the extended ranges therefore have no guaranteed coverage level and are not formal prediction intervals.

## Overall conclusion

The study finds that cohort heterogeneity in religiosity varies by dimension: H1 is supported, H2 receives no convincing support, and H3 is partially supported. H4 is supported by aggregate MAE (1.29 versus 2.78 pp). Under the baseline scenario for 2036, we expect 57.6% of adults to believe in God (scenario range: 48.5–66.5%), 67.0% to belong to a denomination (58.1–75.6%), and 16.2% to practise regularly (8.1–24.5%). Conditional on relative cohort stability, the central estimates indicate declining believing and practice relative to 2017–2018. Belonging remains the least reliable dimension because of historical heterogeneity and systematic overestimation in the back-cast. The gap between belonging and practice is consistent with the hypothesis that denominational identity serves a cultural or familial role, but respondents’ motivations were not investigated. The forecast describes the conditional contribution of cohort replacement rather than an established future level of religiosity.

## Reproducibility and project materials

analysis.ipynb and src/ — data preparation, cohort calculations, validation and forecasting; results/ — aggregate tables; docs/ — interactive GitHub Pages website; SCENARIO_2036.md — separate scenario for a general audience. A full rebuild requires the original EVS/WVS and Destatis archives; microdata are not published in accordance with the IVS Conditions of Use. This report uses saved results and code rather than a new full run of every stage. MY_FORECAST.md and AI_LOG.md are provided separately, reflecting the actual chronology of the work.

## Sources

EVS (2022). EVS Trend File 1981–2017. GESIS, ZA7503, v3.0.0. DOI: 10.4232/1.14021. WVS: World Values Survey Trend File 1981–2022, v4.1 (supplied archive). Common dictionary, merge syntax and conditions of use: https://www.worldvaluessurvey.org/WVSEVStrend.jsp. National technical reports for WVS Germany 1997, 2006, 2013 and 2017–2018. Destatis, GENESIS-Online, table 12421-0002: https://genesis.destatis.de/datenbank/online/table/12421-0002/.
