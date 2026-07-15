-- ==========================================
-- Exploratory SQL Queries
-- N100 Financial Intelligence Platform
-- ==========================================

-- 1. Total number of companies
SELECT COUNT(*) AS total_companies
FROM companies;

-- 2. Total records in Profit & Loss
SELECT COUNT(*) AS total_profit_records
FROM profitandloss;

-- 3. Total records in Balance Sheet
SELECT COUNT(*) AS total_balance_records
FROM balancesheet;

-- 4. Total records in Cash Flow
SELECT COUNT(*) AS total_cashflow_records
FROM cashflow;

-- 5. Top 10 companies by ROE
SELECT id, company_name, roe_percentage
FROM companies
ORDER BY roe_percentage DESC
LIMIT 10;

-- 6. Top 10 companies by Market Capitalization
SELECT company_id, year, market_cap_crore
FROM market_cap
ORDER BY market_cap_crore DESC
LIMIT 10;

-- 7. Number of companies in each sector
SELECT broad_sector, COUNT(*) AS total_companies
FROM sectors
GROUP BY broad_sector
ORDER BY total_companies DESC;

-- 8. Average Market Capitalization
SELECT ROUND(AVG(market_cap_crore), 2) AS average_market_cap
FROM market_cap;

-- 9. Total Stock Price Records
SELECT COUNT(*) AS total_stock_price_records
FROM stock_prices;

-- 10. Top 10 companies by Maximum Sales
SELECT company_id,
       MAX(sales) AS highest_sales
FROM profitandloss
GROUP BY company_id
ORDER BY highest_sales DESC
LIMIT 10;
