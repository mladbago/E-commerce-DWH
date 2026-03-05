{{
    config(
        materialized='table',
        alias='dim_carrier',
        schema='silver',
        unique_key='carrier_key'
    )
}}

SELECT
    carrier_key,
    TRIM(carrier_code) AS carrier_code,
    TRIM(carrier_name) AS carrier_name,
    TRIM(service_level) AS service_level,
        -- Removing spaces, dashes, or formatting from phone numbers
    REPLACE(REPLACE(contact_phone, ' ', ''), '-', '') AS contact_phone
FROM {{ var('bronze_schema') }}.ext_carriers
    WHERE carrier_key IS NOT NULL