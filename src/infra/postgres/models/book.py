from uuid import UUID

from sqlalchemy import UUID as PGUUID, text, ForeignKey, String, Integer
from sqlalchemy.orm import Mapped, mapped_column

from src.infra.postgres.models.base import Base


class AuthorBook(Base):
    __tablename__ = 'author_book'

    id: Mapped[UUID] = mapped_column(
        PGUUID(as_uuid=True),
        primary_key=True,
        server_default=text("gen_random_uuid()")
    )
    authors: Mapped[UUID] = mapped_column(
        PGUUID(as_uuid=True),
        ForeignKey('authors.id'),
    )
    book: Mapped[UUID] = mapped_column(
        PGUUID(as_uuid=True),
        ForeignKey('book.id'),
    )


class Book(Base):
    __tablename__ = 'book'

    id: Mapped[UUID] = mapped_column(
        PGUUID(as_uuid=True),
        primary_key=True,
        server_default=text("gen_random_uuid()")
    )
    title: Mapped[str] = mapped_column(String)
    publication_year: Mapped[int] = mapped_column(Integer)
    pages: Mapped[int] = mapped_column(Integer)
    genre: Mapped[str] = mapped_column(String)
