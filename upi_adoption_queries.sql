-- ============================================================================
-- Project: UPI & Digital Payments Adoption & UX Friction Analysis
-- Author: Dhruv Chhaganlal Shah (Project Lead, 5-Member Community Study Team)
-- Region: Mumbai Metropolitan Region (Badlapur, Thane, Kalyan, Ghatkopar)
-- Dataset: upi_adoption_community_survey_60.csv (N = 60 Community Respondents)
-- ============================================================================

CREATE TABLE upi_community_survey (
    respondent_id VARCHAR(10) PRIMARY KEY,
    age_cohort VARCHAR(30) NOT NULL,
    gender VARCHAR(10) NOT NULL,
    mmr_locality VARCHAR(25) NOT NULL,
    adoption_status VARCHAR(35) NOT NULL,
    transaction_frequency VARCHAR(35) NOT NULL,
    primary_friction_barrier VARCHAR(35) NOT NULL,
    preferred_upi_app VARCHAR(20) NOT NULL,
    security_concern_level VARCHAR(15) NOT NULL,
    field_onboarding_intervention VARCHAR(25) NOT NULL,
    field_notes TEXT
);

-- 1. Cohort-Wise Digital Payment Adoption & Friction Rate (N = 60)
SELECT
    age_cohort,
    COUNT(*) AS total_respondents,
    SUM(CASE WHEN adoption_status IN ('Active Daily User', 'Regular User') THEN 1 ELSE 0 END) AS independent_users,
    ROUND(
        SUM(CASE WHEN adoption_status IN ('Active Daily User', 'Regular User') THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        1
    ) AS independent_adoption_pct,
    SUM(CASE WHEN primary_friction_barrier <> 'None' THEN 1 ELSE 0 END) AS users_reporting_friction,
    ROUND(
        SUM(CASE WHEN primary_friction_barrier <> 'None' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        1
    ) AS friction_incidence_pct
FROM upi_community_survey
GROUP BY age_cohort
ORDER BY independent_adoption_pct DESC;

-- 2. Primary UX & Security Barriers Across Age Groups
SELECT
    primary_friction_barrier,
    COUNT(*) AS respondent_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 1) AS share_of_total_pct,
    SUM(CASE WHEN age_cohort = '60+ (Senior Citizen)' THEN 1 ELSE 0 END) AS senior_citizen_count
FROM upi_community_survey
GROUP BY primary_friction_barrier
ORDER BY respondent_count DESC;

-- 3. Senior Citizen (60+) Onboarding Bottleneck Audit
SELECT
    respondent_id,
    mmr_locality,
    adoption_status,
    primary_friction_barrier,
    security_concern_level,
    field_onboarding_intervention,
    field_notes
FROM upi_community_survey
WHERE age_cohort = '60+ (Senior Citizen)'
ORDER BY security_concern_level DESC;