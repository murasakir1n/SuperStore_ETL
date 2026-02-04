import pandas as pd
from dotenv import load_dotenv
import os
from sqlalchemy import create_engine

from logging_config import logger_setup

logger = logger_setup(__name__)

load_dotenv()

db = os.getenv('DB_CONN')
engine = create_engine(db)


def three_best_seller(engine):

    logger.info('Fetching Top 3 best sellers by category')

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
    try:
        return pd.read_sql(three_best_sellers, engine)
        logger.info('Top 3 best sellers by category data was succesfully loaded')
    except Exception as e:
        logger.error('Failed to fetch Top 3 best sellers by category data', exc_info=True)
        raise


def get_five_states_sales(engine):

    logger.info('Fetching Top States by sales data')

    five_states_sales = """
        select state, round(sum(sales)::numeric, 2) as total_sales from orders
        group by state
        order by total_sales desc
        limit 5;
    """

    try:
        return pd.read_sql(five_states_sales, engine)
        logger.info('Top States by sales data was succesfully loaded')
    except Exception as e:
        logger.error('Failed to fetch Top 3 best sellers by category data', exc_info=True)
        raise


def get_categories_profit(engine):

    logger.info('Fetching Top categories with most sales')

    categories_profit = """
        select category, round(sum(sales)::numeric, 2) as sales from orders
        group by category
        order by sales desc;
    """
    try:
        return pd.read_sql(categories_profit, engine)
        logger.info('Top categories by sales data was succuesfully loaded')
    except Exception as e:
        logger.error('Failed to fetch Top categories with most sales', exc_info=True)
        raise

def get_most_profitable_subcategories(engine):

    logger.info('Fetching Top sub categories by sales')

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

    try:
        return pd.read_sql(most_profitable_subcategories, engine)
        logger.info('Top sub categories by sales data was succesfully loaded')
    except Exception as e:
        logger.error('Failed to fetch Top sub categories by sales data', exc_info=True)
        raise


def get_ten_cities_most_orders(engine):

    logger.info('Fetching Top cities by count of orders')

    ten_cities_most_orders = """
        select city, count(city) from orders 
        group by city
        order by count(city) desc
        limit 10
    """

    try:
        return pd.read_sql(ten_cities_most_orders, engine)
        logger.info('Top cities by count of orders data was succesfully loaded')
    except Exception as e:
        logger.error('Failed to fetch Top cities by count of orders', exc_info=True)
        raise


def get_most_popular_ship_mode(engine):

    logger.info('Fetching Most popular shipping mode')

    most_popular_ship_mode = """
        select ship_mode, count(ship_mode) from orders
        group by ship_mode
        order by count(ship_mode) desc
    """

    try:
        return pd.read_sql(most_popular_ship_mode, engine)
        logger.info('Most popular shipping mode data was succesfully loaded')
    except Exception as e:
        logger.error('Failed to fetch Most popular shipping mode', exc_info=True)
        raise

