import pytest
from dotenv import load_dotenv

load_dotenv(".env.test", override=True)

from sqlalchemy import text
from db import ENGINE

assert "ep-tiny-grass-bg0z27dy-pooler" in (
    ENGINE.url.host or "<unknown>"
)

@pytest.fixture(autouse=True)
def clean_products():
    with ENGINE.begin() as conn:
        conn.execute(text("delete from products"))
    yield