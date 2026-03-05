{{
    config(
        materialized='table',
        alias='stg_dim_agent',
        schema='silver',
        unique_key='agent_key'
    )
}}

SELECT
    agent_key,
    TRIM(employee_id) AS employee_id,
    TRIM(agent_name) AS agent_name,
    UPPER(TRIM(department)) AS department_name,
    getdate() as created_at
FROM
    {{ var('bronze_schema') }}.ext_agents