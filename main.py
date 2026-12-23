from decimal import Decimal
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Response
from pydantic import BaseModel, Field
from sqlalchemy import Connection, text

from db import get_conn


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
def create_products(payload: ProductCreate, conn: Annotated[Connection, Depends(get_conn)]):
    result = conn.execute(text("insert into products (name, price, category, in_stock) values (:name, :price, :category, :in_stock) returning *"), payload.model_dump())
    conn.commit()
    row = result.mappings().first()
    if row is None:
        raise HTTPException(status_code=400, detail="Failed to create product")
    return row

@app.get("/products", response_model=list[Product])
def get_products(conn: Annotated[Connection, Depends(get_conn)], category: str | None = None):
    result = conn.execute(text("select * from products"))
    rows = result.mappings().all()
    product_list = [Product(**row) for row in rows]
    if category is not None:
        product_list = [product for product in product_list if product.category == category]
    return product_list

@app.get("/products/{product_id}", response_model=Product)
def get_product_by_id(product_id: int, conn: Annotated[Connection, Depends(get_conn)]):

    result = conn.execute(text("select * from products where id = :product_id"), {"product_id": product_id})
    
    row = result.mappings().first()
    if row is None:
        raise HTTPException(status_code=404, detail="Product not found")
    
    return row

@app.put("/products/{product_id}", response_model=Product)
async def update_product(conn: Annotated[Connection, Depends(get_conn)], product_id: int, payload: ProductCreate):
    result = conn.execute(text("update products set name = :name, price = :price, category = :category, in_stock = :in_stock where id = :product_id returning *"), {**payload.model_dump(), "product_id": product_id})
    conn.commit()
    row = result.mappings().first()
    if row is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return row

@app.delete("/products/{product_id}", status_code=204)
async def delete_product(product_id: int, conn: Annotated[Connection, Depends(get_conn)]):
    result = conn.execute(text("delete from products where id = :product_id"), {"product_id": product_id})
    conn.commit()
    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="Product not found")