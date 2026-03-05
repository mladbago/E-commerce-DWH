{{
    config(
        materialized='incremental',
        alias='stg_fact_shipments',
        schema='silver',
        unique_key='tracking_number'
    )
}}

SELECT
    CAST(ship_date_key AS INTEGER) AS ship_date_key,
    carrier_key,
    customer_key,
    TRIM(tracking_number) AS tracking_number,
    TRIM(order_id) AS order_id,
    CAST(shipping_cost AS DECIMAL(10,2)) AS shipping_cost,
    CAST(package_weight_kg AS DECIMAL(10,2)) AS package_weight_kg
FROM {{ var('bronze_schema') }}.ext_fact_shipments
    WHERE CAST(package_weight_kg AS DECIMAL(10,2)) >= 0