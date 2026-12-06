-- E-commerce Sales Analysis (SQLite-compatible)

-- 1. Overall KPIs
SELECT
    ROUND(SUM(net_sales), 2) AS total_net_sales,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(net_sales) / COUNT(DISTINCT order_id), 2) AS average_order_value,
    SUM(quantity) AS units_sold
FROM ecommerce_orders;

-- 2. Monthly sales trend
SELECT strftime('%Y-%m', order_date) AS month,
       ROUND(SUM(net_sales), 2) AS net_sales
FROM ecommerce_orders
GROUP BY month
ORDER BY month;

-- 3. Sales by product category
SELECT category, ROUND(SUM(net_sales), 2) AS net_sales
FROM ecommerce_orders
GROUP BY category
ORDER BY net_sales DESC;

-- 4. Sales by city
SELECT city, ROUND(SUM(net_sales), 2) AS net_sales
FROM ecommerce_orders
GROUP BY city
ORDER BY net_sales DESC;

-- 5. Sales channel performance
SELECT sales_channel, COUNT(DISTINCT order_id) AS orders,
       ROUND(SUM(net_sales), 2) AS net_sales
FROM ecommerce_orders
GROUP BY sales_channel
ORDER BY net_sales DESC;

-- 6. Order status distribution
SELECT order_status, COUNT(*) AS order_count,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM ecommerce_orders), 2) AS pct_orders
FROM ecommerce_orders
GROUP BY order_status
ORDER BY order_count DESC;

-- 7. Best-selling products by units
SELECT product, SUM(quantity) AS units_sold,
       ROUND(SUM(net_sales), 2) AS net_sales
FROM ecommerce_orders
GROUP BY product
ORDER BY units_sold DESC
LIMIT 10;

-- 8. Delivered sales only (realized sales proxy)
SELECT ROUND(SUM(net_sales), 2) AS delivered_sales
FROM ecommerce_orders
WHERE order_status = 'Delivered';
