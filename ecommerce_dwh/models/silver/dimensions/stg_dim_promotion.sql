{{
    config(
        materialized='table',
        alias='stg_dim_promotion',
        schema='silver',
        unique_key='promotion_key'
    )
}}

SELECT
    promotion_key,
    UPPER(TRIM(promo_code)) AS promo_code,
    CAST(discount_percentage AS DECIMAL(5,2)) AS discount_percentage
FROM {{ var('bronze_schema') }}.ext_promotions
WHERE promotion_key IS NOT NULL