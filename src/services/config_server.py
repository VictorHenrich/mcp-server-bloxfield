from pathlib import Path
from typing import Dict, Any

from core.yml_loader import YMLLoader
from schemas.server_config import ServerConfigSchema, ServerData
from schemas.server_config import KnowledgeDataItem, KnowledgeName
from schemas.rules import RulesConfigSchema
from schemas.skills import SkillsConfigSchema
from schemas.agents import AgentsConfigSchema
import settings


class ConfigServerService:
    def __init__(
        self, server_config_path: Path = Path(settings.SERVER_CONFIG_PATH)
    ) -> None:
        self.__server_config_path: Path = server_config_path.resolve()

        self.__server_config: ServerConfigSchema = YMLLoader.load(
            self.__server_config_path
        )

    def __load_knowledge_config(self, knowledge_name: KnowledgeName) -> Dict[str, Any]:
        config: KnowledgeDataItem = self.__server_config["knowledge"][knowledge_name]

        if not config["enabled"]:
            raise RuntimeError(f"Knowledge category is disabled: {knowledge_name}")

        path: Path = self.__server_config_path.parent / config["path"]

        return YMLLoader.load(path)

    def get_knowledge_base_dir(self) -> Path:
        path: Path = (
            self.__server_config_path.parent
            / self.__server_config["knowledge"]["base_directory"]
        )

        return path.resolve()

    def get_project_specifications_dir(self) -> Path:
        path: Path = (
            self.get_knowledge_base_dir()
            / self.__server_config["knowledge"]["project_specifications"]["path"]
        )

        return path.resolve()

    def get_server_data(self) -> ServerData:
        return self.__server_config["server"]

    def is_knowledge_enabled(self, knowledge_name: KnowledgeName) -> bool:
        return self.__server_config["knowledge"][knowledge_name]["enabled"]

    def load_rules_config(self) -> RulesConfigSchema:
        return self.__load_knowledge_config("rules")

    def load_skills_config(self) -> SkillsConfigSchema:
        return self.__load_knowledge_config("skills")

    def load_agents_config(self) -> AgentsConfigSchema:
        return self.__load_knowledge_config("agents")
