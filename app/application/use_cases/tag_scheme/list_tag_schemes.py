"""List tag schemes use case."""

from app.application.dtos.tag_scheme import TagSchemeResult
from app.application.interfaces.repositories import ITagSchemeRepository


class ListTagSchemesUseCase:
    """Lists tag schemes via the repository."""

    def __init__(self, repo: ITagSchemeRepository) -> None:
        self._repo = repo

    async def execute(self) -> list[TagSchemeResult]:
        """Return all tag schemes."""
        return await self._repo.list()
