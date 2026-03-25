SELECT
    p.product_id,
    p.product_name,
    p.category,
    SUM(oi.quantity) AS total_quantity_sold,
    SUM(p.price * oi.quantity) AS total_sales,
    RANK() OVER (ORDER BY SUM(p.price * oi.quantity) DESC) AS sales_rank
FROM products p
JOIN order_items oi
    ON p.product_id = oi.product_id
GROUP BY
    p.product_id,
    p.product_name,
    p.category
ORDER BY sales_rank;