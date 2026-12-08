from typing import TypedDict


class KnowledgeItemConfigSchema(TypedDict):
    id: str
    name: str
    description: str
    file: str
    enabled: bool
