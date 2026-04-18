import pandas as pd
from sqlalchemy import create_engine

# Read cleaned data
file_path = "../data/cleaned/cleaned_sales_data.csv"
df = pd.read_csv(file_path)

# PostgreSQL connection
username = "postgres"
password = "123"
host = "localhost"
port = "5432"
database = "sales_etl_db"

engine = create_engine(
    f"postgresql://{username}:{password}@{host}:{port}/{database}"
)

# Load data into PostgreSQL
df.to_sql(
    "sales_data",
    engine,
    if_exists="append",
    index=False
)

print("Data loaded successfully into PostgreSQL!")