from typing import Any, Sequence

from sqlalchemy import select

from src.infra.postgres.models import Author
from src.infra.postgres.storage.base_storage import PostgresStorage


class AuthorStorage(PostgresStorage[Author]):

    async def get_authors(self, author_ids: list[str]) -> Sequence[Any]:
        stmt = (
            select(Author)
            .where(Author.id.in_(author_ids))
        )
        query = await self._db.scalars(stmt)
        return query.all()
