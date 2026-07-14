CREATE DATABASE EcommerceDB;
USE EcommerceDB;

CREATE TABLE Ecommerce_Customer_Analytics (
    OrderID INT PRIMARY KEY,
    CustomerID INT NOT NULL,
    CustomerName VARCHAR(100) NOT NULL,
    Gender VARCHAR(10),
    Age INT,
    City VARCHAR(50),
    Category VARCHAR(50),
    Product VARCHAR(100),
    Quantity INT,
    Price DECIMAL(10,2),
    Discount DECIMAL(10,2),
    Sales DECIMAL(12,2),
    Profit DECIMAL(12,2),
    OrderDate DATE,
    PaymentMode VARCHAR(30)
);
-- Total Sales
SELECT SUM(Sales) AS TotalSales
FROM CLEANED_DATA;

-- Total Profit
SELECT SUM(Profit) AS TotalProfit
FROM CLEANED_DATA;

-- Total Orders
SELECT COUNT(OrderID)
FROM CLEANED_DATA;

-- Total Customers
SELECT COUNT(DISTINCT CustomerID)
FROM CLEANED_DATA;

-- Top 10 Customers
SELECT CustomerName,
SUM(Sales) AS Sales
FROM CLEANED_DATA
GROUP BY CustomerName
ORDER BY Sales DESC
LIMIT 10;

-- Top 10 Products
SELECT Product,
SUM(Sales)
FROM CLEANED_DATA
GROUP BY Product
ORDER BY SUM(Sales) DESC
LIMIT 10;

-- Sales by Category
SELECT Category,
SUM(Sales)
FROM CLEANED_DATA
GROUP BY Category;

-- Profit by Category
SELECT Category,
SUM(Profit)
FROM CLEANED_DATA
GROUP BY Category;

-- Sales by City
SELECT City,
SUM(Sales)
FROM CLEANED_DATA
GROUP BY City;

-- Payment Mode
SELECT PaymentMode,
COUNT(*)
FROM CLEANED_DATA
GROUP BY PaymentMode;

-- Monthly Sales
SELECT
MONTH(OrderDate) AS Month,
SUM(Sales)
FROM CLEANED_DATA
GROUP BY MONTH(OrderDate);

-- Average Order Value
SELECT AVG(Sales)
FROM CLEANED_DATA;

-- Highest Profit Product
SELECT Product,
SUM(Profit)
FROM CLEANED_DATA
GROUP BY Product
ORDER BY SUM(Profit) DESC
LIMIT 1;


