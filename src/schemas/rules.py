from typing import TypedDict, List
from schemas.knowledge_config import KnowledgeItemConfigSchema



class RuleItemConfigData(KnowledgeItemConfigSchema):
    priority: str
    tags: List[str]


class RulesConfigSchema(TypedDict):
    rules: List[RuleItemConfigData]