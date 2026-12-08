from typing import List, Optional
from pathlib import Path

from schemas.knowledge_config import KnowledgeItemConfigSchema


class KnowledgeService:
    def __init__(self, knowledge_items: List[KnowledgeItemConfigSchema], knowledge_base_dir: Path):
        self.__knowledge_items: List[KnowledgeItemConfigSchema] = knowledge_items

        self.__knowledge_base_dir: Path = Path(knowledge_base_dir)

    def get_item(
        self,
        id: str,
        enabled: Optional[bool] = True,
    ) -> KnowledgeItemConfigSchema:
        for item in self.__knowledge_items:
            if item["id"] == id and (enabled is None or item["enabled"] == enabled):
                return item

        raise LookupError(f"Knowledge item not found: {id}")

    def search_items(
        self,
        query: str = "",
        enabled: Optional[bool] = True,
    ) -> List[KnowledgeItemConfigSchema]:
        normalized_query: str = query.casefold().strip()
        results: List[KnowledgeItemConfigSchema] = []

        for item in self.__knowledge_items:
            if enabled is not None and item["enabled"] != enabled:
                continue

            searchable_values = [
                value
                for value in item.values()
                if isinstance(value, str)
            ]
            
            searchable_values.extend(
                value
                for values in item.values()
                if isinstance(values, list)
                for value in values
                if isinstance(value, str)
            )

            if not normalized_query or any(
                normalized_query in value.casefold()
                for value in searchable_values
            ):
                results.append(item)

        return results

    def load_item(self, item: KnowledgeItemConfigSchema) -> str:
        filename: Path = self.__knowledge_base_dir / item["file"]

        with filename.open(mode="r", encoding="utf-8") as file:
            return file.read()