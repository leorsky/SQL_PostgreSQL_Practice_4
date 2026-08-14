# CREATE TABLE categories (
#     category_id SERIAL PRIMARY KEY,
#     category_name VARCHAR(100) NOT NULL UNIQUE
# );
#
# CREATE TABLE products (
#     product_id SERIAL PRIMARY KEY,
#     product_name VARCHAR(100) NOT NULL,
#     price NUMERIC(10, 2) NOT NULL,
#     quantity INT NOT NULL,
#     category_id INT REFERENCES categories(category_id)
# );
#
# INSERT INTO categories (category_name)
# VALUES
#     ('Phones'),
#     ('Laptops'),
#     ('TV'),
#     ('Tablets'),
#     ('Accessories');
#
# INSERT INTO products
#     (product_name, price, quantity, category_id)
# VALUES
#     ('iPhone 15', 999.00, 10, 1),
#     ('iPhone 15 Pro', 1299.00, 5, 1),
#     ('Samsung Galaxy S24', 899.00, 8, 1),
#     ('Google Pixel 9', 799.00, 12, 1),
#
#     ('MacBook Air M3', 1499.00, 7, 2),
#     ('MacBook Pro M3', 2499.00, 3, 2),
#     ('Dell XPS 15', 1799.00, 6, 2),
#     ('Lenovo ThinkPad X1', 1599.00, 4, 2),
#
#     ('Samsung QLED 55', 1199.00, 9, 3),
#     ('LG OLED 65', 1999.00, 4, 3),
#     ('Sony Bravia 55', 1399.00, 6, 3),
#
#     ('iPad Air', 699.00, 15, 4),
#     ('iPad Pro', 1099.00, 6, 4),
#     ('Samsung Galaxy Tab', 599.00, 11, 4),
#
#     ('AirPods Pro', 249.00, 20, 5),
#     ('Magic Mouse', 99.00, 25, 5),
#     ('USB-C Hub', 49.00, 30, 5),
#     ('Mechanical Keyboard', 129.00, 18, 5);
#
# SELECT COUNT(*)
# FROM products;
#
# SELECT COUNT(*)
# FROM products
# WHERE price > 800;
#
# SELECT SUM(price)
# FROM products;
#
# SELECT SUM(price)
# FROM products
# WHERE price > 700;
#
# SELECT AVG(price)
# FROM products;
#
# SELECT MIN(price)
# FROM products;
#
# SELECT MAX(price)
# FROM products;
#
# SELECT category_id, COUNT(*) AS product_count
# FROM products
# GROUP BY category_id;
#
# SELECT category_id, SUM(price) AS total_price
# FROM products
# GROUP BY category_id;
#
# SELECT category_id, AVG(price) AS average_price
# FROM products
# GROUP BY category_id;
#
# SELECT category_id, MIN(price) AS minimum_price
# FROM products
# GROUP BY category_id;
#
# SELECT category_id, MAX(price) AS maximum_price
# FROM products
# GROUP BY category_id;
#
# SELECT category_id, COUNT(*) AS product_count
# FROM products
# GROUP BY category_id
# HAVING COUNT(*) > 3;
#
# SELECT category_id, SUM(price) AS total_price
# FROM products
# GROUP BY category_id
# HAVING SUM(price) > 3000;
#
# SELECT category_id, AVG(price) AS average_price
# FROM products
# GROUP BY category_id
# HAVING AVG(price) > 1000;
#
# SELECT category_id, MIN(price) AS minimum_price
# FROM products
# GROUP BY category_id
# HAVING MIN(price) > 500;
#
# SELECT category_id, MAX(price) AS maximum_price
# FROM products
# GROUP BY category_id
# HAVING MAX(price) > 1500;
#
# SELECT
#     category_id,
#     COUNT(*) AS product_count,
#     SUM(price) AS total_price,
#     AVG(price) AS average_price,
#     MIN(price) AS minimum_price,
#     MAX(price) AS maximum_price
# FROM products
# GROUP BY category_id
# HAVING COUNT(*) >= 3
# ORDER BY average_price DESC;