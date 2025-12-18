from uuid import UUID

from fastapi import APIRouter

from src.modules.books.controller import BookControllerDep
from src.modules.books.schemas import BookResponse, BookCreateRequest

router = APIRouter(prefix="/books")


@router.get("/")
async def get(controller: BookControllerDep, author_id: UUID | None = None) -> list[BookResponse]:
    return await controller.read_books(author_id)


@router.post("/")
async def post(request_schema: BookCreateRequest, controller: BookControllerDep) -> BookResponse:
    return await controller.create_book(data=request_schema.model_dump())
