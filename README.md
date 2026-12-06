# E-commerce Sales Analysis

A beginner-friendly Business Analyst portfolio project using a synthetic e-commerce orders dataset. It demonstrates data cleaning, KPI analysis, SQL querying, and business recommendations.

## Business problem
An online retailer wants to understand sales performance, product/category contribution, customer purchasing patterns, and order outcomes to identify practical growth opportunities.

## Project structure
- `ecommerce_orders.csv` — 500 synthetic order records (no real customer data)
- `analysis.py` — data validation, KPI calculations, charts, and findings
- `sql_analysis.sql` — reusable SQL queries for common business questions
- `outputs/` — generated charts and summary tables after running the analysis
- `requirements.txt` — Python dependencies

## Key questions
1. What are total net sales and average order value?
2. Which categories and cities generate the most revenue?
3. Which sales channel contributes most to revenue?
4. What share of orders are delivered, returned, or cancelled?
5. How do monthly sales change over the year?

## Run locally
```bash
pip install -r requirements.txt
python analysis.py
```
The script creates an `outputs/` folder containing CSV summaries and PNG charts.

## KPIs
- **Net sales:** sum of `net_sales`
- **Orders:** distinct `order_id` count
- **Average order value (AOV):** net sales divided by orders
- **Units sold:** sum of `quantity`
- **Return rate:** returned orders divided by all orders
- **Cancellation rate:** cancelled orders divided by all orders

## Notes
This is a portfolio demonstration using generated sample data. Results are illustrative and should not be represented as actual company performance. The script reports revenue across all order statuses; for a stricter realized-sales view, filter to delivered orders.

## Suggested GitHub description
`Business Analyst portfolio project: e-commerce sales analysis using Python, pandas, SQL, and data visualization.`
