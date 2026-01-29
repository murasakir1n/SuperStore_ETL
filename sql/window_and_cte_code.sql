/*get whole table*/
select * from orders;

/* Top 3 best sellers by category */

with ranked as (
	select *, 
		row_number() over(
			partition by category
		order by sales desc
	) as rn
	from orders
)
select * 
from ranked 
where rn <= 3;



/* Top 5 states by summary sales */

select state, round(sum(sales)::numeric, 2) as total_sales from orders
group by state
order by total_sales desc
limit 5;

/*profit of categories */

select category, round(sum(sales)::numeric, 2) as sales from orders
group by category
order by sales desc;


/* 5 most profitable sub-category */

with sub_sales as (
	select 
		category, 
		sub_category, 
		sum(sales) as total_sales 
	from orders
	group by category, sub_category
),

ranked as (
	select 
		category, 
		sub_category,
		total_sales,
		row_number() over(
		partition by category
		order by total_sales desc
		) as rn
	from sub_sales
)

select 
	category,
	sub_category,
	total_sales
from ranked 
where rn <= 3 
order by category, sub_category, total_sales desc


/* Average ship time */

select avg((ship_date)::date - (order_date)::date) as average_ship_time
from orders

/* top 10 city with most orders */
	
select city, count(city) from orders 
group by city
order by count(city) desc
limit 10

/*Most popular ship mode */
	
select ship_mode, count(ship_mode) from orders
group by ship_mode
order by count(ship_mode) desc

SHOW server_encoding



