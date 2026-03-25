INSERT INTO customers (customer_id, customer_name, gender, age, prefecture) VALUES
(1, '佐藤太郎', 'M', 34, 'Tokyo'),
(2, '鈴木花子', 'F', 29, 'Osaka'),
(3, '高橋健', 'M', 41, 'Fukuoka'),
(4, '田中美咲', 'F', 25, 'Aichi');

INSERT INTO products (product_id, product_name, category, price) VALUES
(1, 'ノートPC', 'Electronics', 120000),
(2, 'マウス', 'Electronics', 3000),
(3, 'ボールペン', 'Stationery', 150),
(4, 'ノート', 'Stationery', 500),
(5, 'デスク', 'Furniture', 30000);

INSERT INTO orders (order_id, customer_id, order_date) VALUES
(1, 1, '2026-03-01'),
(2, 2, '2026-03-02'),
(3, 1, '2026-03-05'),
(4, 3, '2026-03-06');

INSERT INTO order_items (order_item_id, order_id, product_id, quantity) VALUES
(1, 1, 1, 1),
(2, 1, 2, 2),
(3, 2, 3, 10),
(4, 2, 4, 5),
(5, 3, 2, 1),
(6, 3, 3, 3),
(7, 4, 5, 1);

INSERT INTO customers (customer_id, customer_name, gender, age, prefecture) VALUES
(5, '山田次郎', 'M', 38, 'Hokkaido');