import sqlite3
import pandas as pd


def recommend_funds(risk_appetite):

    # Validate risk appetite
    risk_appetite = risk_appetite.strip().capitalize()

    valid_risks = ['Low', 'Moderate', 'High']

    if risk_appetite not in valid_risks:
        raise ValueError(
            "Risk appetite must be Low, Moderate, or High"
        )

    # Connect to database
    conn = sqlite3.connect('mf_analytics.db')

    query = """
    SELECT
        d.amfi_code,
        d.scheme_name,
        d.fund_house,
        d.category,
        d.risk_grade,
        p.sharpe_ratio,
        p.std_dev_ann_pct,
        p.max_drawdown_pct,
        p.expense_ratio_pct

    FROM dim_fund d

    INNER JOIN fact_performance p
        ON d.amfi_code = p.amfi_code

    WHERE LOWER(d.risk_grade) = LOWER(?)

    AND p.sharpe_ratio IS NOT NULL

    ORDER BY p.sharpe_ratio DESC

    LIMIT 3
    """

    recommendations = pd.read_sql_query(
        query,
        conn,
        params=(risk_appetite,)
    )

    conn.close()

    return recommendations


# MAIN PROGRAM
if __name__ == "__main__":

    print("MUTUAL FUND RECOMMENDATION SYSTEM")

    risk = input(
        "Enter risk appetite (Low/Moderate/High): "
    )

    result = recommend_funds(risk)

    if result.empty:

        print("No matching funds found.")

    else:

        print("\nTOP 3 RECOMMENDED FUNDS\n")

        print(result.to_string(index=False))