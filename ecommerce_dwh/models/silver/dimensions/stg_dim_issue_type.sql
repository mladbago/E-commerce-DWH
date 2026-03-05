{{
    config(
        materialized='table',
        alias='stg_dim_issue_type',
        schema='silver',
        unique_key='issue_key'
    )
}}

SELECT
    issue_key,
    UPPER(TRIM(issue_code)) AS issue_code,
    TRIM(issue_category) AS issue_category,
    TRIM(issue_name) AS issue_name,
    TRIM(severity_level) AS severity_level
FROM {{ var('bronze_schema') }}.ext_issue_types
WHERE issue_key IS NOT NULL