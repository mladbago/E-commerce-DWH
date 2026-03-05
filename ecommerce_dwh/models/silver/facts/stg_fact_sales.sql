{{
    config(
        materialized='incremental',
        alias='stg_fact_sales',
        schema='silver',
        unique_key='order_id'
    )
}}

SELECT
    CAST(sale_date_key AS INTEGER) AS sale_date_key,
    customer_key,
    product_key,
    promotion_key,
    CAST(quantity_sold AS INTEGER) AS quantity_sold,
    CAST(unit_price AS DECIMAL(10,2)) AS unit_price,
    CAST(total_amount AS DECIMAL(10,2)) AS total_amount,
    TRIM(order_id) AS order_id
FROM {{ var('bronze_schema') }}.ext_fact_sales
    WHERE CAST(quantity_sold AS INTEGER) > 0
