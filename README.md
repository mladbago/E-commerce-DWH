# E-Commerce Analytics Hub: Medallion Architecture Data Warehouse

This repository contains the code and infrastructure definitions for a scalable, end-to-end Data Warehouse built for an e-commerce business. The project implements a Medallion Architecture (Bronze, Silver, Gold layers) using modern cloud data engineering practices.

## 🏗️ Current Status: Phase 1 - Logical Data Modeling

The project is currently in the initial design phase. Before writing any ETL code or provisioning cloud infrastructure, the foundational business processes and logical models have been strictly defined to ensure historical accuracy and reporting performance.

### The Dimensional Model (Star Schema)
The architecture follows Kimball dimensional modeling principles, structured to answer questions across three core business processes:
1. **Sales & Checkout** (`fact_sales`)
2. **Order Fulfillment & Logistics** (`fact_shipments`)
3. **Customer Support** (`fact_support`)

**Key Design Features:**
* **Slowly Changing Dimensions (SCD Type 2):** Implemented on the `dim_customer` and `dim_product` tables to track historical changes accurately over time.
* **Surrogate Keys:** Standardized MD5 hashed surrogate keys used across all dimension and fact tables to decouple analytical data from source-system ID changes.
* **Degenerate Dimensions:** Maintained source system transaction IDs (`order_id`, `tracking_number`, `ticket_id`) directly in the fact tables for auditing and data lineage.

### Entity-Relationship Diagram (ERD)

![E-Commerce Data Warehouse Logical Model](./assets/ecommerce_dwh_diagram.png)

*(Note: The technical implementation involving AWS S3, Redshift, and dbt for data transformation is currently under development.)*