# Azure Data Pipeline for Retail Sales Analytics

**By Mettu Nitish Goud** · Data / Business Intelligence Analyst · Hyderabad, India

> **Note:** This portfolio project uses synthetic sample data to demonstrate an Azure ETL design. No client or employer data is included.

## Business problem

Retail sales data arrives from multiple channels in raw files. Business teams need clean, trusted, dashboard-ready tables without manual Excel work every day.

## Architecture

![Azure Data Pipeline Architecture](images/architecture.png)

**CSV/API sources → Azure Data Factory → ADLS Gen2 (Bronze/Silver) → Azure SQL Database (Gold) → Power BI**

## Pipeline design

1. **Ingest:** Azure Data Factory Copy activity loads daily sales files into ADLS Gen2 Bronze.
2. **Clean:** Data Flow / SQL transformations remove duplicates, standardise city and category names, validate amounts, and handle missing values in Silver.
3. **Model:** Azure SQL Gold tables store fact and dimension tables for reporting.
4. **Serve:** Power BI connects to Gold tables for sales, category, city, and channel dashboards.
5. **Automate refresh:** Azure Logic Apps triggers the ADF pipeline on schedule, checks run status, and sends success/failure alerts so reporting data refreshes without manual work.

## Sample data

- 1,500 synthetic sales orders
- Total net sales in sample: **₹3.86 crore**
- Fields: order, date, city, category, product, quantity, price, discount, net amount, channel

## Files

| File | Purpose |
|---|---|
| `data/raw_sales_sample.csv` | Synthetic raw sales data |
| `sql/create_gold_tables.sql` | Azure SQL fact/dimension table DDL |
| `sql/transformations.sql` | Cleaning and aggregation queries |
| `adf/pipeline_definition.json` | Sample ADF pipeline structure |
| `images/architecture.png` | Architecture diagram |
| `build_project.py` | Reproducible sample-data builder |

## Tools and skills

Azure Data Factory · Azure Logic Apps · ADLS Gen2 · Azure SQL Database · ETL/ELT · SQL · Data modelling · Power BI · Data quality checks

## Data quality checks

- Duplicate order ID check
- Null checks on date, city, category, and amount
- Negative amount and invalid discount checks
- Row-count reconciliation between Bronze, Silver, and Gold
- Daily load status logging
