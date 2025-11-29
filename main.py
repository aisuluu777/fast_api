import uvicorn
from fastapi import FastAPI, HTTPException
from schemas import ProductSchema
from sqlalchemy.orm import Session
from models import Product, User, Base
from database import engine, session_local

app = FastAPI()

Base.metadata.create_all(bind=engine)



product_list = []


@app.get("/products")
def get_products():
    return product_list

@app.get("/products/{id}")
def get_detail_product(item_id: int):
    for item in product_list:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")


@app.post("/products")
def create_product(products: ProductSchema):
    for item in product_list:
        if products.id == item.id:
            raise HTTPException(status_code=409, detail="This Item already exist")
    product_list.append(products)
    return products

@app.put("/products/{item_id}")
def update_product(item_id: int, product: ProductSchema):
    for index, item in enumerate(product_list):
        if item.id == item_id:
            product_list[index] = product.dict()
            return product


@app.delete("/products/{item_id}")
def delete_product(item_id: int):
    for index, item in enumerate(product_list):
        if item.id == item_id:
            product_list.pop(index)
            return {"msg": "Product deleted"}
    raise HTTPException(status_code=404, detail="Item not found")




if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)


# @app.post("/products")
# def create_product_list(product: List[ProductSchema]):
#     for item in product:
#         if item.id in product_list:
#             raise HTTPException(status_code=409, detail="Product already exists")
#         else:
#             product_list.append({
#                 "id": item.id,
#                 "name": item.name,
#                 "description": item.description,
#                 "price": item.price,
#                 "stock": item.stock,
#                 "tags": item.tags
#             })

