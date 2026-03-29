-- Staging: clean column names and cast types
SELECT
    order_id,
    customer_id,
    order_month,
    order_year,
    delivery_days::INTEGER           AS delivery_days,
    is_late::BOOLEAN                 AS is_late,
    total_payment::NUMERIC(10,2)     AS total_payment,
    payment_type,
    item_count::INTEGER              AS item_count,
    freight_value::NUMERIC(10,2)     AS freight_value,
    customer_city,
    customer_state
FROM ecommerce.orders_fact
WHERE delivery_days IS NOT NULL
  AND total_payment  > 0
