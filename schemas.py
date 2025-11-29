from pydantic import BaseModel, Field
from typing import Annotated, List, Optional

class ProductAddSchema(BaseModel):
    name: str = Field(max_length=150)
    description: str = Field(max_length=300)
    price: float = Field(gt=0)
    stock: int
    tags: List[str]


class ProductSchema(ProductAddSchema):
    id: int = Field(ge=1)
    name: str = Field(max_length=150)
    description: str = Field(max_length=300)
    price: float = Field(gt=0)
    stock: int
    tags: List[str]

    class Config:
        orm_mode = True