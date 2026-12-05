
-- ============================================================
-- PESAPAP GROWTH ANALYTICS
-- SQL ANALYSIS QUERIES
-- Database: pesapap.db
-- ============================================================


-- QUERY 1: CUSTOMER DISTRIBUTION BY ACQUISITION CHANNEL
-- Business question:
-- Which acquisition channels bring the most customers?

SELECT
    acquisition_channel,
    COUNT(*) AS total_customers
FROM users
GROUP BY acquisition_channel
ORDER BY total_customers DESC;


-- QUERY 2: TRANSACTION PERFORMANCE BY PRODUCT
-- Business question:
-- Which mobile money products generate the highest
-- transaction volume and gross transaction value?

SELECT
    product,
    COUNT(txn_id) AS total_transactions,
    SUM(amount) AS gross_transaction_value,
    ROUND(AVG(amount), 2) AS average_transaction_value
FROM transactions
GROUP BY product
ORDER BY gross_transaction_value DESC;


-- QUERY 3: CUSTOMERS WITH HIGH TRANSACTION ACTIVITY
-- Business question:
-- Which customers have made more than four transactions?
-- Demonstrates GROUP BY and HAVING.

SELECT
    u.user_id,
    u.county,
    COUNT(t.txn_id) AS transaction_count,
    ROUND(SUM(t.amount), 2) AS total_transaction_value
FROM users AS u
INNER JOIN transactions AS t
    ON u.user_id = t.user_id
GROUP BY
    u.user_id,
    u.county
HAVING COUNT(t.txn_id) > 4
ORDER BY transaction_count DESC;


-- QUERY 4: CUSTOMER TRANSACTION VALUE BY ACQUISITION CHANNEL
-- Business question:
-- How much transaction value is associated with each
-- customer acquisition channel?
-- Demonstrates JOIN and GROUP BY.

SELECT
    u.acquisition_channel,
    COUNT(DISTINCT u.user_id) AS total_customers,
    COUNT(t.txn_id) AS total_transactions,
    ROUND(SUM(t.amount), 2) AS gross_transaction_value
FROM users AS u
LEFT JOIN transactions AS t
    ON u.user_id = t.user_id
GROUP BY u.acquisition_channel
ORDER BY gross_transaction_value DESC;


-- QUERY 5: MONTHLY TRANSACTION PERFORMANCE
-- Business question:
-- How does transaction activity change over time?

SELECT
    STRFTIME('%Y-%m', txn_date) AS transaction_month,
    COUNT(txn_id) AS total_transactions,
    ROUND(SUM(amount), 2) AS gross_transaction_value,
    ROUND(AVG(amount), 2) AS average_transaction_value
FROM transactions
GROUP BY STRFTIME('%Y-%m', txn_date)
ORDER BY transaction_month;


-- QUERY 6: MONTH-ON-MONTH TRANSACTION VALUE
-- Business question:
-- Is gross transaction value increasing or decreasing?
-- Demonstrates a CTE and the LAG window function.

WITH monthly_totals AS (
    SELECT
        STRFTIME('%Y-%m', txn_date) AS transaction_month,
        SUM(amount) AS monthly_value
    FROM transactions
    GROUP BY STRFTIME('%Y-%m', txn_date)
),

monthly_comparison AS (
    SELECT
        transaction_month,
        monthly_value,

        LAG(monthly_value) OVER (
            ORDER BY transaction_month
        ) AS previous_month_value

    FROM monthly_totals
)

SELECT
    transaction_month,
    ROUND(monthly_value, 2) AS monthly_value,
    ROUND(previous_month_value, 2) AS previous_month_value,

    ROUND(
        monthly_value - previous_month_value,
        2
    ) AS value_change,

    CASE
        WHEN previous_month_value IS NULL THEN 'No previous month'
        WHEN monthly_value > previous_month_value THEN 'Increase'
        WHEN monthly_value < previous_month_value THEN 'Decrease'
        ELSE 'No change'
    END AS monthly_status

FROM monthly_comparison
ORDER BY transaction_month;
