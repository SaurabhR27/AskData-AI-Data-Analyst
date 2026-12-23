-- AskData AI: business analysis queries
-- Revenue and profit by category
SELECT category, ROUND(SUM(sales),2) AS revenue, ROUND(SUM(profit),2) AS profit,
       ROUND(100.0*SUM(profit)/NULLIF(SUM(sales),0),2) AS profit_margin_pct
FROM sales GROUP BY category ORDER BY revenue DESC;

-- Monthly revenue trend
SELECT strftime('%Y-%m', order_date) AS month, ROUND(SUM(sales),2) AS revenue
FROM sales GROUP BY month ORDER BY month;

-- Regional performance
SELECT region, COUNT(DISTINCT order_id) AS orders, ROUND(SUM(sales),2) AS revenue,
       ROUND(SUM(profit),2) AS profit
FROM sales GROUP BY region ORDER BY profit DESC;

-- Best-selling products
SELECT product, SUM(quantity) AS units_sold, ROUND(SUM(sales),2) AS revenue
FROM sales GROUP BY product ORDER BY revenue DESC LIMIT 10;

-- Discount analysis
SELECT discount, COUNT(*) AS transactions, ROUND(AVG(profit),2) AS avg_profit,
       ROUND(AVG(sales),2) AS avg_sales
FROM sales GROUP BY discount ORDER BY discount;
