from typing import Any, Sequence

from sqlalchemy import select

from src.infra.postgres.models.book import AuthorBook
from src.infra.postgres.models import Author
from src.infra.postgres.storage.base_storage import PostgresStorage


class AuthorBookStorage(PostgresStorage[Author]):

    async def get_author_book(self, book_id: int) -> Sequence[Any]:
        stmt = (
            select(AuthorBook)
            .where(AuthorBook.book == book_id)
        )
        query = await self._db.scalars(stmt)
        return query.all()

    async def create_author_book(self, book_id: str, author_ids: list[str]):
        author_books = []
        for author_id in author_ids:
            object_ = AuthorBook(
                authors=author_id,
                book=book_id
            )
            self._db.add(object_)
            author_books.append(object_)
        await self._db.flush(author_books)
        return author_books
