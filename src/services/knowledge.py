from typing import List, Dict, Any, Optional
from pathlib import Path

from schemas.knowledge_config import KnowledgeItemConfigSchema



class KnowledgeService:
    def __init__(self, knowledge_items: List[KnowledgeItemConfigSchema], knowledge_base_dir: Path):
        self.__knowledge_items: List[KnowledgeItemConfigSchema] = knowledge_items

        self.__knowledge_base_dir: Path = Path(knowledge_base_dir)

    def __apply_filters(
        self,
        item: KnowledgeItemConfigSchema,
        filters: Dict[str, Any]
    ) -> Optional[KnowledgeItemConfigSchema]:
        enabled: Optional[bool] = filters.get("enabled")

        if enabled is not None and item["enabled"] != enabled:
            return
        
        return item
                
    def get_item(
        self, 
        id: str,
        **filters: Any
    ) -> KnowledgeItemConfigSchema:
        for item in self.__knowledge_items:
            if item["id"] == id:
                return self.__apply_filters(item, filters)

        raise Exception("item not found!")

    def load_item(self, item: KnowledgeItemConfigSchema) -> str:
        filename: Path = self.__knowledge_base_dir / item["file"]

        with filename.open(mode="r") as file:
            return file.read()