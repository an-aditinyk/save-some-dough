CREATE DATABASE IF NOT EXISTS inventory_optimizer;
USE inventory_optimizer;

DROP TABLE IF EXISTS online_retail;

CREATE TABLE online_retail (
    Invoice VARCHAR(20),
    StockCode VARCHAR(20),
    Description VARCHAR(255),
    Quantity INT,
    InvoiceDate DATETIME,
    Price DECIMAL(10, 2),
    Customer_ID VARCHAR(20),
    Country VARCHAR(100)
);