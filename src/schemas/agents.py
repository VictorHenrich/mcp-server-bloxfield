from typing import TypedDict, List
from schemas.knowledge_config import KnowledgeItemConfigSchema



class AgentItemConfigData(KnowledgeItemConfigSchema):
    skills: List[str]
    rules: List[str]
    capabilities: List[str]


class AgentsConfigSchema(TypedDict):
    agents: List[AgentItemConfigData]