from typing import Any, Dict, List, Optional

from schemas.project_specification import (
    ProjectSpecificationDocument,
    ProjectSpecificationSearchResult,
)
from services.project_specification import ProjectSpecificationsService


class ProjectSpecificationsController:
    def __init__(self, specifications_service: ProjectSpecificationsService) -> None:
        self.__specifications_service: ProjectSpecificationsService = (
            specifications_service
        )

    def create(
        self,
        project_id: str,
        category: str,
        specification_id: str,
        name: str,
        content: str,
        version: str = "1.0",
        status: str = "draft",
        tags: Optional[List[str]] = None,
        dependencies: Optional[List[str]] = None,
    ) -> Dict[str, Any]:
        return self.__specifications_service.create(
            project_id=project_id,
            category=category,
            specification_id=specification_id,
            name=name,
            content=content,
            version=version,
            status=status,
            tags=tags,
            dependencies=dependencies,
        )

    def read(
        self,
        project_id: str,
        category: str,
        specification_id: str,
    ) -> ProjectSpecificationDocument:
        return self.__specifications_service.read(
            project_id=project_id,
            category=category,
            specification_id=specification_id,
        )

    def search(
        self,
        project_id: str,
        query: str = "",
        category: Optional[str] = None,
        status: Optional[str] = None,
        tag: Optional[str] = None,
        limit: int = 20,
    ) -> List[ProjectSpecificationSearchResult]:
        return self.__specifications_service.search(
            project_id=project_id,
            query=query,
            category=category,
            status=status,
            tag=tag,
            limit=limit,
        )
