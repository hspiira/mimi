"""Create tag scheme use case."""

from app.application.dtos.tag_scheme import TagSchemeCreate, TagSchemeResult
from app.application.interfaces.repositories import ITagSchemeRepository
from app.domain.exceptions import ValidationException


class CreateTagSchemeUseCase:
    """Creates a tag scheme. Code and name required."""

    def __init__(self, repo: ITagSchemeRepository) -> None:
        self._repo = repo

    async def execute(self, data: TagSchemeCreate) -> TagSchemeResult:
        if not (data.code and data.code.strip()):
            raise ValidationException(
                "Tag scheme code must be non-empty", field="code"
            )
        if not (data.name and data.name.strip()):
            raise ValidationException(
                "Tag scheme name must be non-empty", field="name"
            )
        return await self._repo.create(data)
