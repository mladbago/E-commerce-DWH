{{
    config(
        materialized='table',
        alias='stg_dim_customer',
        schema='silver',
        unique_key='customer_key'
    )
}}

SELECT
    customer_key,
    TRIM(customer_id) AS customer_id,
    LOWER(TRIM(email)) AS email,
    TRIM(address) AS address,
    TRIM(city) AS city,
    TRIM(state) AS state,
    TRIM(postal_code) AS postal_code,
    REPLACE(REPLACE(phone_number, ' ', ''), '-', '') AS phone_number
FROM {{ var('bronze_schema') }}.ext_customers
WHERE customer_key IS NOT NULL