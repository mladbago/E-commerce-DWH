{{
    config(
        materialized='incremental',
        alias='stg_fact_support',
        schema='silver',
        unique_key='ticket_id'
    )
}}

SELECT
    cAST(open_date_key AS INTEGER) AS open_date_key,
    agent_key,
    issue_key,
    customer_key,
    TRIM(ticket_id) AS ticket_id,
    CAST(resolution_time_hrs AS DECIMAL(10,2)) AS resolution_time_hrs,
    CAST(customer_satisfaction_score AS INTEGER) AS customer_satisfaction_score,
    CAST(interactions_count AS INTEGER) AS interactions_count
FROM {{ var('bronze_schema') }}.ext_fact_support
    WHERE CAST(resolution_time_hrs AS DECIMAL(10,2)) >= 0
    AND CAST(resolution_time_hrs AS DECIMAL(10,2)) < 10000