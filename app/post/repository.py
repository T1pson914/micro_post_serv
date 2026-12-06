from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession
from .models import Post,Category
from .schemas import CategorySchema,CategoryCreateSchema,PostSchema,PostCreateShema



class CategoryRepository:


    def __init__(self, session: AsyncSession) -> None:
        self.session = session


    async def get_posts_by_title(self, title: str) -> list[PostSchema] | None:
        category = await self.session.scalar(select(Category).where(Category.title==title).options(selectinload(Category.posts)))
        if not category:
            return None
        posts = []
        for post in category.posts:
            posts.append(PostSchema(            
                post_id=post.post_id,
                title=post.title,
                content=post.content,
                category=post.category.title,
                created_at=post.created_at)
            )
        return posts


    async def get_by_id(self, category_id: int) -> CategorySchema | None:
        category = await self.session.scalar(select(Category).where(Category.category_id==category_id))
        if not category:
            return None
        return CategorySchema(category_id=category.category_id,title=category.title)


    async def create_category(self, payload: CategoryCreateSchema) -> bool:
        try:
            category = Category(**(payload.model_dump()))
            self.session.add(category)
            await self.session.commit()
        except SQLAlchemyError:
            await self.session.rollback()
            return False
        return True



class PostRepository:


    def __init__(self,session: AsyncSession) -> None:
        self.session = session


    async def get_by_id(self, post_id: int) -> PostSchema | None:
        post = await self.session.scalar(select(Post).where(Post.post_id==post_id).options(selectinload(Post.category)))
        if not post:
            return None
        return PostSchema(
            post_id=post.post_id,
            title=post.title,
            content=post.content,
            category=post.category.title,
            created_at=post.created_at
        )


    async def get_by_title(self, title: str) -> PostSchema | None:
        post = await self.session.scalar(select(Post).where(Post.title==title).options(selectinload(Post.category)))
        if not post:
            return None
        return PostSchema(
            post_id=post.post_id,
            title=post.title,
            content=post.content,
            category=post.category.title,
            created_at=post.created_at
        )

    
    async def create_post(self, payload: PostCreateShema) -> bool:
        try:
            post = Post(**(payload.model_dump()))
            self.session.add(post)
            await self.session.commit()
        except SQLAlchemyError:
            await self.session.rollback()
            return False
        return True
