-- Write your query below
select customers.name from customers where customers.name not in (select customers.name from customers right join orders on orders.customer_id = customers.id);