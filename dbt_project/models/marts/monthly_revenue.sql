-- Monthly revenue summary by state
SELECT
    order_month,
    customer_state,
    COUNT(order_id)                  AS total_orders,
    ROUND(SUM(total_payment), 2)     AS total_revenue,
    ROUND(AVG(delivery_days), 1)     AS avg_delivery_days,
    SUM(CASE WHEN is_late THEN 1 ELSE 0 END)  AS late_orders,
    ROUND(
        100.0 * SUM(CASE WHEN is_late THEN 1 ELSE 0 END) / COUNT(*), 1
    )                                AS late_pct
FROM {{ ref('stg_orders') }}
GROUP BY order_month, customer_state
ORDER BY order_month, total_revenue DESC
