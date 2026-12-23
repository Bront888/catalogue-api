import os

from dotenv import load_dotenv
from sqlalchemy import text

from db import ENGINE

def check_conn():

    print(f"Using dialect: {ENGINE.dialect.name}, driver: {ENGINE.dialect.driver}")

    with ENGINE.connect() as conn:
        result = conn.execute(text("select * from products"))
        for row in result:
            print(row)

if __name__ == "__main__":
    check_conn()