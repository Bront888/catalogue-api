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