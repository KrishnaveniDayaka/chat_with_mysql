CREATE DATABASE IF NOT EXISTS sales_db;
USE sales_db;

CREATE TABLE IF NOT EXISTS products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL,
    price DECIMAL(10, 2) NOT NULL
);

CREATE TABLE IF NOT EXISTS sales (
    sale_id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    city VARCHAR(50) NOT NULL,
    sale_date DATE NOT NULL,
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

INSERT INTO products (product_name, category, price) VALUES
('Laptop', 'Electronics', 55000.00),
('Smartphone', 'Electronics', 20000.00),
('Headphones', 'Accessories', 2000.00),
('Office Chair', 'Furniture', 8000.00),
('Water Bottle', 'Accessories', 500.00);

INSERT INTO sales (product_id, quantity, city, sale_date) VALUES
(1, 3, 'Hyderabad', '2026-11-05'),
(2, 10, 'Hyderabad', '2026-11-12'),
(3, 25, 'Hyderabad', '2026-11-18'),
(4, 5, 'Hyderabad', '2026-11-20'),
(5, 40, 'Hyderabad', '2026-11-25'),
(1, 2, 'Bangalore', '2026-11-08'),
(2, 7, 'Chennai', '2026-11-15'),
(3, 12, 'Bangalore', '2026-11-22'),
(4, 3, 'Chennai', '2026-11-28'),
(5, 30, 'Bangalore', '2026-11-30');