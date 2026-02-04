import pandas as pd
from sqlalchemy import text, create_engine
import psycopg2
from dotenv import load_dotenv
import os
from pathlib import Path

load_dotenv(Path(__file__).resolve().parents[1] / ".env")

try:

    data = '../data/Superstore.csv'
    table_name = 'orders'

    load_dotenv()
    db = os.getenv('DB_CONN')
    engine = create_engine(db)
    with engine.connect() as conn:
        print('Connect')



    df = pd.read_csv(data,
                     encoding='cp1252',
                     on_bad_lines = 'skip',
                     encoding_errors='replace')

    print(f'Readed {len(df)} lines and {len(df.columns)} columns')

    df.columns = df.columns.str.replace(' ', '_').str.lower()
    df.columns = df.columns.str.replace('-', '_').str.lower()

    df.to_sql(table_name,
              con=engine,
              if_exists='replace',
              index=False,
              method='multi',
              chunksize=10000)

    print(f'Table {table_name} was created and data was extracted')

except Exception as e:
    print(f'Table was not created and data not extracted \n Error: {e}')



