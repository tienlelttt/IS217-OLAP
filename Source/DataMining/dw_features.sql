-- Read-only feature set for Chapter 5, one row per startup_id, from StartupSurvival_DW.
-- macro_climate, market_size_score and competition_intensity are not stored in the DW.
SET NOCOUNT ON;
SELECT
    f.startup_id, i.industry, t.founding_year, u.funding_path,
    r.founder_prior_exits, r.prior_failures, r.domain_experience_years, r.technical_cofounder, r.age_of_founder,
    e.did_customer_validation, e.premature_scaling,
    f.total_raised_usd, f.monthly_burn_rate, f.runway_months, f.n_cofounders, f.pivots,
    f.product_market_fit_score, f.unit_economics_score, f.marketing_effectiveness,
    f.cofounder_conflict, f.team_completeness,
    f.failed
FROM dbo.Fact_Startup AS f
INNER JOIN dbo.Dim_Industry  AS i ON i.industry_key  = f.industry_key
INNER JOIN dbo.Dim_Time      AS t ON t.time_key      = f.time_key
INNER JOIN dbo.Dim_Funding   AS u ON u.funding_key   = f.funding_key
INNER JOIN dbo.Dim_Founder   AS r ON r.founder_key   = f.founder_key
INNER JOIN dbo.Dim_Execution AS e ON e.execution_key = f.execution_key
ORDER BY f.startup_id;  -- fixed row order keeps the train/test split reproducible
