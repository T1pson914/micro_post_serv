from pydantic import BaseModel
from datetime import datetime



class CategorySchema(BaseModel):
    category_id: int
    title: int



class CategoryCreateSchema(BaseModel):
    title: str



class PostSchema(BaseModel):
    post_id: int
    title: str
    content: str
    category: str
    created_at: datetime


class PostCreateShema(BaseModel):
    title: str
    content: str
    category_id: int
