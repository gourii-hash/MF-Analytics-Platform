MF Analytics Platform

Data Dictionary

Project: MF Analytics Platform
Organization: Bluestock Fintech
Phase: Day 2 – Data Cleaning & Database Integration

This document describes the five cleaned datasets used in the MF Analytics Platform. The datasets contain mutual fund AUM, scheme performance, NAV history, portfolio holdings and investor transactions.

⸻

1. clean_aum.csv

Description: Contains monthly Assets Under Management (AUM) information for different mutual fund houses.

Column	Data Type	Description
date	DATE	Reporting date
fund_house	TEXT	Name of the mutual fund company
aum_lakh_crore	FLOAT	AUM expressed in lakh crore
aum_crore	INTEGER	AUM expressed in crore
num_schemes	INTEGER	Number of schemes managed by the fund house

2. clean_performance.csv

Description: Contains mutual fund scheme performance, risk and rating metrics.

Column	Data Type	Description
amfi_code	INTEGER	Unique AMFI scheme identifier
scheme_name	TEXT	Name of the mutual fund scheme
fund_house	TEXT	Mutual fund company
category	TEXT	Mutual fund category
plan	TEXT	Investment plan
return_1yr_pct	FLOAT	One-year return percentage
return_3yr_pct	FLOAT	Three-year return percentage
return_5yr_pct	FLOAT	Five-year return percentage
benchmark_3yr_pct	FLOAT	Three-year benchmark return
alpha	FLOAT	Excess risk-adjusted return
beta	FLOAT	Market sensitivity
sharpe_ratio	FLOAT	Risk-adjusted return measure
sortino_ratio	FLOAT	Downside risk-adjusted return
std_dev_ann_pct	FLOAT	Annualized standard deviation
max_drawdown_pct	FLOAT	Maximum observed portfolio decline
aum_crore	FLOAT	Scheme AUM in crore
expense_ratio_pct	FLOAT	Annual expense ratio percentage
morningstar_rating	FLOAT	Morningstar scheme rating
risk_grade	TEXT	Risk classification

3. clean_nav.csv

Description: Contains historical Net Asset Value (NAV) information and daily returns for mutual fund schemes.

Column	Data Type	Description
amfi_code	INTEGER	Unique AMFI scheme identifier
date	DATE	NAV recording date
nav	FLOAT	Net Asset Value per unit
daily_return	FLOAT	Daily NAV return

4. clean_holdings.csv

Description: Contains portfolio holdings information showing the stocks and sectors in which mutual funds invest.

Column	Data Type	Description
amfi_code	INTEGER	Unique AMFI scheme identifier
stock_symbol	TEXT	Stock exchange symbol
stock_name	TEXT	Company name
sector	TEXT	Industry sector
weight_pct	FLOAT	Percentage weight in the portfolio
market_value_cr	FLOAT	Market value in crore
current_price_inr	FLOAT	Current stock price in INR
portfolio_date	DATE	Portfolio reporting date

5. clean_transactions.csv

Description: Contains investor transaction records used to analyze investment patterns, demographics and payment preferences.

Column	Data Type	Description
investor_id	INTEGER	Unique investor identifier
transaction_date	DATE	Date of transaction
amfi_code	INTEGER	Unique AMFI scheme identifier
transaction_type	TEXT	Type of transaction
amount_inr	FLOAT	Transaction amount in INR
state	TEXT	Investor’s state
city	TEXT	Investor’s city
city_tier	TEXT	City classification
age_group	TEXT	Investor age category
gender	TEXT	Investor gender
annual_income_lakh	FLOAT	Annual income in lakh
payment_mode	TEXT	Transaction payment method
kyc_status	TEXT	Investor KYC verification status

⸻

Database Information

Database Name: mf_analytics.db

The database contains cleaned mutual fund datasets imported from CSV files using SQLite.

The datasets support:

* Mutual fund performance analysis.
* AUM comparison across fund houses.
* Historical NAV trend analysis.
* Portfolio and sector allocation analysis.
* Investor demographic analysis.
* Transaction and payment pattern analysis.

⸻

End of Data Dictionary