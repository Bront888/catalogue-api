from pydantic import BaseModel, Field
from decimal import Decimal
from fastapi import FastAPI, Response


class ProductCreate(BaseModel):
    name: str = Field(min_length=1)
    price: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    category: str
    in_stock: bool = True

class Product(ProductCreate, ):
    id: int

products: dict[int, Product] = {}
next_id: int = 1

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Healthy status"}

@app.post("/products", response_model=Product, status_code=201)
async def create_products(payload: ProductCreate):
    global next_id
    product = Product(id=next_id, **payload.model_dump())
    products[next_id] = product
    next_id += 1
    return product

@app.get("/products", response_model=list[Product])
async def get_products(category: str | None = None):
    product_list = list(products.values())
    if category is not None:
        if category not in [product.category for product in product_list]:
            return None
        else:
            product_list = [product for product in product_list if product.category == category]
    return product_list