"""Update tag scheme use case."""

from app.application.dtos.tag_scheme import TagSchemeResult, TagSchemeUpdate
from app.application.interfaces.repositories import ITagSchemeRepository
from app.domain.exceptions import ValidationException


class UpdateTagSchemeUseCase:
    """Updates a tag scheme by id. Only provided fields are updated."""

    def __init__(self, repo: ITagSchemeRepository) -> None:
        self._repo = repo

    async def execute(self, id: str, data: TagSchemeUpdate) -> TagSchemeResult | None:
        if data.code is not None and not data.code.strip():
            raise ValidationException(
                "Tag scheme code must be non-empty", field="code"
            )
        if data.name is not None and not data.name.strip():
            raise ValidationException(
                "Tag scheme name must be non-empty", field="name"
            )
        return await self._repo.update(id, data)
