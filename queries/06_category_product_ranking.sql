SELECT
    p.category,
    p.product_name,
    SUM(p.price * oi.quantity) AS total_sales,
    RANK() OVER (
        PARTITION BY p.category
        ORDER BY SUM(p.price * oi.quantity) DESC
    ) AS category_rank
FROM products p
JOIN order_items oi
    ON p.product_id = oi.product_id
GROUP BY
    p.category,
    p.product_name
ORDER BY
    p.category,
    category_rank;