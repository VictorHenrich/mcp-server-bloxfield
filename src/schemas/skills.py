from typing import TypedDict, List
from schemas.knowledge_config import KnowledgeItemConfigSchema


class SkillItemConfigData(KnowledgeItemConfigSchema):
    dependencies: List[str]
    tags: List[str]


class SkillsConfigSchema(TypedDict):
    skills: List[SkillItemConfigData]
