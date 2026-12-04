import os

from dotenv import load_dotenv
from sqlalchemy import text

from db import ENGINE

load_dotenv()

def get_database_url():
    url = os.environ["DATABASE_URL"]


    expected_prefix = "postgresql+psycopg://"

    if url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql+psycopg://", 1)
    elif url.startswith("postgresql://"):
        url = url.replace("postgresql://", "postgresql+psycopg://", 1)

    if not url.startswith(expected_prefix):
        actual_prefix = url.split("://")[0] if "://" in url else "unknown"
        raise ValueError(
            f"Invalid DB URL prefix: expected '{expected_prefix}', got"
            f" '{actual_prefix}://'"
        )
    return url

def check_conn():

    print(f"Using dialect: {ENGINE.dialect.name}, driver: {ENGINE.dialect.driver}")

    with ENGINE.connect() as conn:
        result = conn.execute(text("select * from products"))
        for row in result:
            print(row)

check_conn()