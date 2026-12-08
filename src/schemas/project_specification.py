from typing import List, TypedDict


class ProjectSpecificationMetadata(TypedDict):
    id: str
    project: str
    name: str
    type: str
    category: str
    version: str
    status: str
    tags: List[str]
    dependencies: List[str]


class ProjectSpecificationDocument(TypedDict):
    metadata: ProjectSpecificationMetadata
    content: str
    path: str


class ProjectSpecificationSearchResult(TypedDict):
    metadata: ProjectSpecificationMetadata
    path: str
    excerpt: str
