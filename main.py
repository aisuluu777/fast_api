import uvicorn
from fastapi import FastAPI, HTTPException, Depends
from schemas import ProductSchema, ProductAddSchema
from sqlalchemy.ext.asyncio import AsyncSession
from models import ProductBase, UserBase, Base
from database import engine, session_local
from typing import Annotated
from sqlalchemy import select

app = FastAPI()

async def get_session():
    async with session_local() as session:
        yield session


SessionDep = Annotated[AsyncSession, Depends(get_session)]

@app.post("/set_up_db")
async def set_up_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    return {"success": True}

product_list = []


@app.get("/products")
async def get_products(products: ProductSchema, session: SessionDep):
    product = select(ProductBase)
    result = await session.execute(product)
    return result.scalars().all()




@app.get("/products/{id}")
async def get_detail_product(item_id: int, products: ProductSchema, session: SessionDep):
    product_item = select(ProductBase).where(ProductBase.id == item_id)
    result = await session.execute(product_item)
    return result.scalar_one_or_none()




@app.post("/products")
async def create_product(products: ProductAddSchema, session: SessionDep):
    new_product = ProductBase(
        name=products.name,
        description=products.description,
        price=products.price,
        stock=products.stock,
        tags=products.tags,
    )
    session.add(new_product)
    await session.commit()
    return {"success": True}


@app.put("/products/{item_id}")
async def update_product(item_id: int, product: ProductSchema, session: SessionDep):
    result = session.execute(select(ProductBase).where(ProductBase.id == item_id))
    product_item = result.scalar_one_or_none()
    if product_item:
        product_item.name = product.name
        product_item.description = product.description
        product_item.price = product.price
        product_item.stock = product.stock
        product_item.tags = product.tags
        await session.commit()
        return {"success": True}
    return {"success": False}





@app.delete("/products/{item_id}")
async def delete_product(item_id: int, session: SessionDep):
    product_item = session.execute(select(ProductBase).where(ProductBase.id == item_id))
    result = product_item.scalar_one_or_none()
    if result:
        await session.delete(result)
        await session.commit()
        return {"success": True}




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

