from typing import List, Optional

from schemas.knowledge_config import KnowledgeItemConfigSchema
from services.knowledge import KnowledgeService


class SkillsController:
    def __init__(self, knowledge_service: KnowledgeService) -> None:
        self.__knowledge_service: KnowledgeService = knowledge_service

    def search(
        self,
        query: str = "",
        enabled: Optional[bool] = True,
    ) -> List[KnowledgeItemConfigSchema]:
        return self.__knowledge_service.search_items(query=query, enabled=enabled)

    def load(self, id: str) -> str:
        item: KnowledgeItemConfigSchema = self.__knowledge_service.get_item(id)
        
        return self.__knowledge_service.load_item(item)