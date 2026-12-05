from pydantic import BaseModel



class CategorySchema(BaseModel):
    category_id: int
    title: int



class PostSchema(BaseModel):
    post_id: int
    title: str
    content: str
    category: CategorySchema



class PostCreateShema(BaseModel):
    title: str
    content: str
    category_id: int