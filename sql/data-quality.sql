-- 1. Every order belongs to a customer that exists.
SELECT o.id
FROM   orders AS o
       LEFT OUTER JOIN
       customers AS c
       ON o.customer_id = c.id
WHERE  c.id IS NULL;

-- 2. No two customers share the same email address
SELECT   email,
         COUNT(*)
FROM     customers
GROUP BY email
HAVING   COUNT(*) > 1;

-- 3. Every order item has a quantity of at least 1.
SELECT *
FROM   order_items
WHERE  quantity < 1
       OR quantity IS NULL;

-- 4. No product has negative stock
SELECT *
FROM   products
WHERE  stock < 0;

-- 5.Every order has at least one item
SELECT o.id
FROM   orders AS o
       LEFT OUTER JOIN
       order_items AS oi
       ON oi.order_id = o.id
WHERE  oi.id IS NULL;