from datetime import datetime,timezone
from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy import Integer,String,ForeignKey,PrimaryKeyConstraint,UniqueConstraint,Text,DateTime
from core import Base



class Category(Base):

    __tablename__ = 'categories'

    category_id: Mapped[int] = mapped_column(Integer)

    title: Mapped[str] = mapped_column(String(40),nullable=False)

    posts: Mapped['Category'] = relationship('Post',back_populates='category')

    __table_args__ = (
        PrimaryKeyConstraint('category_id',name='pk_categories'),
        UniqueConstraint('title','uq_categories_title')
    )



class Post(Base):

    __tablename__ = 'posts'

    post_id: Mapped[int] = mapped_column(Integer)

    title: Mapped[str] = mapped_column(String(200),nullable=False)

    content: Mapped[str] = mapped_column(Text,nullable=False)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),nullable=False,default=lambda : datetime.now(timezone.utc))

    updated_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True),nullable=True)

    category_id: Mapped[int] = mapped_column(ForeignKey('categories.category_id',ondelete='CASCADE'),nullable=False)

    category: Mapped['Category'] = relationship('Category',back_populates='posts')

    user_id: Mapped[int] = mapped_column(Integer,nullable=False)

    __table_args__ = (
        PrimaryKeyConstraint('post_id',name='pk_posts'),
        UniqueConstraint('title',name='uq_posts_title'),
    )
