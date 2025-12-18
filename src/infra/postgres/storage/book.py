from typing import Sequence, Any
from uuid import UUID

from sqlalchemy import select, Row, and_

from src.infra.postgres.models.book import Book, AuthorBook
from src.infra.postgres.storage.base_storage import PostgresStorage


class BookStorage(PostgresStorage[Book]):
    async def create_book(self, title: str, publication_year: int, pages: int, genre: str) -> Book:
        object_ = Book(
            title=title,
            publication_year=publication_year,
            pages=pages,
            genre=genre
        )
        self._db.add(object_)
        await self._db.flush([object_])
        return object_

    async def read_books(self, author_id: UUID | None) -> Sequence[Row[tuple[Any, Any]]]:
        stmt = (
            select(Book)
        )
        if author_id:
            stmt = stmt.join(AuthorBook, and_(AuthorBook.book == Book.id, AuthorBook.authors == str(author_id)))
        query = await self._db.scalars(stmt)
        return query.all()
