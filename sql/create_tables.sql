CREATE TABLE sales_data (
    order_id INT PRIMARY KEY,
    customer_name VARCHAR(100),
    product VARCHAR(100),
    quantity INT,
    price INT,
    order_date DATE,
    city VARCHAR(100),
    payment_method VARCHAR(50),
    total_amount INT
);