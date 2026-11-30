from pydantic import BaseModel, Field
from decimal import Decimal

class Product(BaseModel):
    id: int
    name: str
    price: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    category: str
    in_stock: bool