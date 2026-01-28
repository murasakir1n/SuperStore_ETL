import pandas as pd
from scr.extract import engine

# three_best_sellers = """
# with ranked as (
# 	select *,
# 		row_number() over(
# 			partition by category
# 		order by sales desc
# 	) as rn
# 	from orders
# )
# select *
# from ranked
# where rn <= 3;
# """
#
# best_sellers_df = pd.read_sql(three_best_sellers, engine)

def three_best_seller(engine):
    three_best_sellers = """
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
    """

    return pd.read_sql(three_best_sellers, engine)

def get_five_states_sales(engine):

    five_states_sales = """
        select state, round(sum(sales)::numeric, 2) as total_sales from orders
        group by state
        order by total_sales desc
        limit 5;
    """

    # five_states_sales_df = pd.read_sql(five_states_sales, engine)
    return pd.read_sql(five_states_sales, engine)

def get_categories_profit(engine):

    categories_profit = """
        select category, round(sum(sales)::numeric, 2) as sales from orders
        group by category
        order by sales desc;
    """
    # categories_profit_df = pd.read_sql(categories_profit, engine)
    return pd.read_sql(categories_profit, engine)

def get_most_profitable_subcategories(engine):

    most_profitable_subcategories = """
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
    """

    # most_profitable_subcategories_df = pd.read_sql(most_profitable_subcategories, engine)
    return pd.read_sql(most_profitable_subcategories, engine)

def get_average_ship_time(engine):

    average_ship_time = """
        select avg((ship_date)::date - (order_date)::date) as average_ship_time
        from orders
    """


    # average_ship_time_df = pd.read_sql(average_ship_time, engine)
    return pd.read_sql(average_ship_time, engine)

def get_ten_cities_most_orders(engine):

    ten_cities_most_orders = """
        select city, count(city) from orders 
        group by city
        order by count(city) desc
        limit 10
    """

    # ten_cities_most_orders_df = pd.read_sql(ten_cities_most_orders, engine)
    return pd.read_sql(ten_cities_most_orders, engine)

def get_most_popular_ship_mode(engine):

    most_popular_ship_mode = """
        select ship_mode, count(ship_mode) from orders
        group by ship_mode
        order by count(ship_mode) desc
    """

    # most_popular_ship_mode_df = pd.read_sql(most_popular_ship_mode, engine)
    return pd.read_sql(most_popular_ship_mode, engine)


