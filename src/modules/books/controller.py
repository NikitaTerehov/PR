from typing import Annotated, AsyncIterator
from uuid import UUID

from fastapi import Depends, HTTPException

from src.infra.postgres.uow import PostgresUnitOfWorkDep
from src.modules.base.controller import BaseController
from src.modules.books.schemas import BookResponse


class BookController(BaseController):
    async def read_books(self, author_id: UUID | None) -> list[BookResponse]:
        books = await self.uow.book.read_books(author_id)
        data = []
        for book in books:
            author_books = await self.uow.author_book.get_author_book(book.id)
            data.append(
                BookResponse(
                    id=book.id,
                    title=book.title,
                    authors=[author_book.authors for author_book in author_books],
                    publication_year=book.publication_year,
                    pages=book.pages,
                    genre=book.genre,
                )
            )
        return data

    async def __check_authors(self, author_ids: list[str]) -> None:
        authors = await self.uow.author.get_authors(author_ids)
        if len(authors) != len(set(authors)):
            raise HTTPException(
                status_code=404,
                detail="One or more authors not found."
            )

    async def create_book(self, data: dict) -> BookResponse:
        await self.__check_authors(data['authors'])
        book = await self.uow.book.create_book(
            title=data['title'],
            publication_year=data['publication_year'],
            pages=data['pages'],
            genre=data['genre'],
        )
        author_books = await self.uow.author_book.create_author_book(book.id, data['authors'])
        return BookResponse(
            id=book.id,
            title=book.title,
            authors=[
                author_book.authors for author_book in author_books
            ],
            publication_year=book.publication_year,
            pages=book.pages,
            genre=book.genre,
        )


async def get_controller(uow: PostgresUnitOfWorkDep) -> AsyncIterator[BookController]:
    yield BookController(uow=uow)


BookControllerDep = Annotated[BookController, Depends(get_controller)]
