from typing import TypedDict


class ServerData(TypedDict):
    name: str
    version: str
    transport: str

class KnowledgeDataItem(TypedDict):
    path: str
    enabled: bool


class KnowledgeData(TypedDict):
    base_directory: str
    rules: KnowledgeDataItem
    skills: KnowledgeDataItem
    agents: KnowledgeDataItem


class ServerConfigSchema(TypedDict):
    server: ServerData
    knowledge: KnowledgeData