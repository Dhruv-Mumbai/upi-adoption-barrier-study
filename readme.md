# UPI & Digital Payments Adoption & UX Friction Analysis (N = 60)


An empirical community field study and quantitative data audit evaluating Unified Payments Interface (UPI) adoption rates, user experience (UX) friction points, and senior citizen onboarding barriers across **60 residents** in the **Mumbai Metropolitan Region (Badlapur, Thane, Kalyan, Ghatkopar, Ambernath, Dombivli)**.



## 1. Individual Contribution & Team Context
* **Project Lead & Primary Data Analyst:** Dhruv Chhaganlal Shah (5-Member Community Research Team, 2026)
* **Tools Used:** Microsoft Excel (Executive Dashboard & Dynamic Formulas), SQL, Python (`pandas`, `matplotlib`), Power BI
* **My Specific Contributions:**
  * Designed the structured community survey instrument covering adoption status, transaction frequency, UX friction barriers, app preference, and security anxiety across 4 age cohorts.
  * Led in-person field interviews and guided UPI onboarding interventions across 6 MMR localities, anonymizing all respondent records (`U01`–`U60`) to protect personally identifiable information (PII).
  * Built the multi-sheet Excel Executive Dashboard (`upi_adoption_barrier_workbook.xlsx`), SQL segmentation queries (`upi_adoption_queries.sql`), and Python statistical testing & visualization script (`upi_adoption_analysis.py`).

## 2. Key Quantitative Findings & Visual Summary

### Cohort-Wise UPI Adoption & Friction Summary (N = 60)
| Age Cohort | Sample Size (`n`) | Independent UPI Adoption (%) | Friction Incidence (%) | High Security Concern (%) | Primary Adoption / Usage Barrier |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **18-25 (Youth)** | 18 | **100.0%** (18/18) | **16.7%** (3/18) | **0.0%** (0/18) | Occasional peak-hour bank server timeout |
| **26-40 (Working Adults)** | 18 | **94.4%** (17/18) | **33.3%** (6/18) | **5.6%** (1/18) | Bank server drops; prefers UPI Lite for micro-payments |
| **41-59 (Middle-Aged)** | 12 | **75.0%** (9/12) | **50.0%** (6/12) | **25.0%** (3/12) | Phishing/scam link anxiety & pending payment hesitation |
| **60+ (Senior Citizens)** | 12 | **41.7%** (5/12) | **100.0%** (12/12) | **58.3%** (7/12) | Small font/UI (`41.7%`), multi-step PIN friction (`33.3%`), fraud fear (`25.0%`) |
| **Total / Overall** | **60** | **81.7%** (49/60) | **45.0%** (27/60) | **18.3%** (11/60) | Senior UX friction & phishing anxiety vs. youth server timeouts |

### Primary UX & Security Barriers Breakdown
| Primary Friction Barrier | Respondent Count (`n`) | Share of Cohort (%) | Senior Citizens (60+) | Analytical Observation |
| :--- | :---: | :---: | :---: | :--- |
| **None (Smooth Experience)** | 33 | 55.0% | 0 | Predominantly 18–40 active daily users comfortable with QR flows |
| **Bank Server Timeout** | 11 | 18.3% | 0 | Main technical pain point for under-60 users during peak hours |
| **Fraud / Phishing Anxiety** | 7 | 11.7% | 3 | Drives family-assisted usage or cash-only preference among 41+ cohorts |
| **Small Font / UI Complexity** | 5 | 8.3% | 5 | Exclusively reported by 60+ users navigating dense payment screens |
| **PIN Entry & UI Friction** | 4 | 6.7% | 4 | Multi-step confirmation & PIN entry confusion among assisted seniors |

### Hypothesis Testing, p-Values & Effect Sizes
To verify that generational gaps in UPI adoption, UX friction, and security anxiety are statistically significant rather than random variation (`N = 60`), two-tailed Chi-Square tests (`df = 1`) and Cramer's V effect sizes were computed in `upi_adoption_analysis.py`:

| Metric Compared | Group A | Group B | Statistical Test | Chi-Square ($\chi^2$) | p-Value | Effect Size (Cramer's V) | Interpretation |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Independent UPI Adoption** | Seniors 60+: **41.7%** (5/12) | Under 60: **91.7%** (44/48) | Chi-Square (`df=1`) | 16.03 | `< 0.0001` | 0.52 | Highly Significant (Large Effect) |
| **UX / Security Friction Rate** | Seniors 60+: **100.0%** (12/12) | Under 60: **31.3%** (15/48) | Chi-Square (`df=1`) | 18.33 | `< 0.0001` | 0.55 | Highly Significant (Large Effect) |
| **High Security Concern** | Age 41+: **41.7%** (10/24) | Age 18–40: **2.8%** (1/36) | Chi-Square (`df=1`) | 14.55 | `0.0001` | 0.49 | Highly Significant (Large Effect) |

## 3. Data Privacy, Methodology & Limitations
* **Privacy & Anonymization:** All participant names and contact details were stripped prior to analysis and replaced with sequential anonymous IDs (`U01`–`U60`) to uphold PII privacy standards.
* **Sampling Design:** Stratified community sample of `N = 60` residents (30 Male, 30 Female) evenly distributed across 6 MMR localities (10 respondents each in Badlapur, Thane, Kalyan, Ghatkopar, Ambernath, and Dombivli).
* **Field Intervention:** 10 high-anxiety/assisted respondents (`16.7%` of the sample, including 7 senior citizens) received hands-on **Guided Onboarding** with a scam-verification checklist.
* **Limitations:** Cross-sectional urban/suburban MMR snapshot (`N = 60`); while sufficiently powered to detect large age-cohort effects (`p < 0.001`), rural adoption dynamics and bank-specific failure rates require a larger multi-region dataset.

## 4. Actionable Product & Community Recommendations
* **Accessible "Senior Mode" UI:** Payment apps (GPay: `68.3%`, PhonePe: `18.3%`, Paytm: `8.3%`) should offer an optional high-contrast, large-font simplified flow with fewer confirmation steps to directly address the `75.0%` of senior friction tied to UI/PIN complexity.
* **UPI Lite for Peak-Hour Reliability:** Promoting on-device UPI Lite wallets for low-value daily retail/transit transactions can eliminate the `18.3%` overall friction caused by bank server timeouts.
* **Local Scam-Safety Onboarding Camps:** Pairing first-time 41+ users with a one-page visual checklist (verifying merchant names, recognizing fake collect requests, and linking a secondary low-balance account) directly reduces fraud anxiety.

## 5. Repository Files
* `upi_adoption_barrier_workbook.xlsx` — Multi-sheet Excel workbook with a dynamic Executive Dashboard (KPI cards, cohort/barrier/app summary tables, and native bar chart) plus the 60-record `Survey_Data` sheet.
* `upi_adoption_community_survey_60.csv` — Anonymized 60-record community field survey dataset (`U01`–`U60`).
* `upi_adoption_analysis.py` — Standalone Python script computing cohort metrics, Chi-Square hypothesis tests, Cramer's V effect sizes, and generating the comparison chart.
* `upi_adoption_queries.sql` — Relational SQL schema and segmentation queries isolating senior citizen onboarding bottlenecks.
* `upi_adoption_cohort_comparison.png` — High-resolution chart comparing Independent UPI Adoption vs. UX/Security Friction Incidence across age cohorts.
* `README.md` — Project documentation, statistical summary, and product recommendations.
