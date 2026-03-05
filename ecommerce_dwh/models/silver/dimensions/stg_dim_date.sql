{{
    config(
        materialized='table',
        alias='stg_dim_date',
        schema='silver',
        unique_key='date_key'
    )
}}

SELECT
    date_key,
    CAST(full_date AS DATE) AS full_date,
    TRIM(day_of_week) AS day_of_week,
    CAST(day AS INTEGER) AS day,
    CAST(month AS INTEGER) AS month,
    CAST(year AS INTEGER) AS year,
    CAST(quarter AS INTEGER) AS quarter
FROM {{ var('bronze_schema') }}.ext_dates
WHERE date_key IS NOT NULL