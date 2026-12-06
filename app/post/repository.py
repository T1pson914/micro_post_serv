from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession
from .models import Post,Category
from .schemas import CategorySchema,PostSchema,PostCreateShema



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
            category=post.category.title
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