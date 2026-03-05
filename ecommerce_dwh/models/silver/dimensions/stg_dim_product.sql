{{
    config(
        materialized='table',
        alias='stg_dim_product',
        schema='silver',
        unique_key='product_key'
    )
}}

SELECT
    product_key,
    TRIM(sku) AS sku,
    TRIM(product_name) AS product_name,
    TRIM(category) AS category
FROM {{ var('bronze_schema') }}.ext_products
WHERE product_key IS NOT NULL