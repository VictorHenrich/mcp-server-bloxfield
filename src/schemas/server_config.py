from typing import Literal, TypedDict


class ServerData(TypedDict):
    name: str
    version: str
    transport: str
    host: str
    port: int


class KnowledgeDataItem(TypedDict):
    path: str
    enabled: bool


class KnowledgeData(TypedDict):
    base_directory: str
    rules: KnowledgeDataItem
    skills: KnowledgeDataItem
    agents: KnowledgeDataItem
    project_specifications: KnowledgeDataItem


class ServerConfigSchema(TypedDict):
    server: ServerData
    knowledge: KnowledgeData


KnowledgeName = Literal["rules", "skills", "agents", "project_specifications"]
