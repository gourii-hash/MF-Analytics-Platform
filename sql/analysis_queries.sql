SELECT
    f.scheme_name,
    f.fund_house,
    p.aum_crore,
    p.return_1yr_pct,
    p.return_3yr_pct,
    p.return_5yr_pct

FROM dim_fund f
JOIN fact_performance p
    ON f.amfi_code = p.amfi_code
ORDER BY p.aum_crore DESC
LIMIT 10;



SELECT
    f.scheme_name,
    f.fund_house,
    p.return_1yr_pct,
    p.return_3yr_pct,
    p.return_5yr_pct,
    p.alpha,
    p.sharpe_ratio
FROM dim_fund f
JOIN fact_performance p
    ON f.amfi_code = p.amfi_code
ORDER BY p.return_3yr_pct DESC
LIMIT 10;



SELECT

    fund_house,
    ROUND(SUM(aum_crore), 2) AS total_aum_crore,
    COUNT(*) AS number_of_records

FROM fact_aum
GROUP BY fund_house
ORDER BY total_aum_crore DESC;



SELECT
    strftime('%Y-%m', transaction_date) AS month,
    COUNT(*) AS total_sip_transactions,
    ROUND(SUM(amount_inr), 2) AS total_sip_amount

FROM fact_transactions
WHERE transaction_type = 'SIP'
GROUP BY month
ORDER BY month;

SELECT
    age_group,
    COUNT(*) AS total_transactions,
    COUNT(DISTINCT investor_id) AS unique_investors,
    ROUND(SUM(amount_inr), 2) AS total_investment
FROM fact_transactions
GROUP BY age_group
ORDER BY total_transactions DESC;

SELECT
    state,
    COUNT(*) AS total_transactions,
    COUNT(DISTINCT investor_id) AS unique_investors,
    ROUND(SUM(amount_inr), 2) AS total_transaction_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_transaction_amount DESC;

SELECT scheme_name, expense_ratio_pct
FROM fact_performance
JOIN dim_fund USING (amfi_code)
WHERE expense_ratio_pct < 1
ORDER BY expense_ratio_pct;

SELECT d.scheme_name, p.return_5yr_pct
FROM dim_fund d
JOIN fact_performance p USING (amfi_code)
ORDER BY p.return_5yr_pct DESC
LIMIT 5;

SELECT transaction_type,
       COUNT(*) AS total_transactions,
       SUM(amount_inr) AS total_amount
FROM fact_transactions
GROUP BY transaction_type;

SELECT state,
       SUM(amount_inr) AS total_investment
FROM fact_transactions
GROUP BY state
ORDER BY total_investment DESC
LIMIT 5;