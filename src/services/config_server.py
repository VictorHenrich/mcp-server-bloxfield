from pathlib import Path
from typing import Dict, Any

from core.yml_loader import YMLLoader
from schemas.server_config import ServerConfigSchema, ServerData
from schemas.rules import RulesConfigSchema
from schemas.skills import SkillsConfigSchema
from schemas.agents import AgentsConfigSchema
import settings


class ConfigServerService:
    def __init__(self, server_config_path: Path = Path(settings.SERVER_CONFIG_PATH)) -> None:
        self.__server_config: ServerConfigSchema = YMLLoader.load(server_config_path)

    def __load_knowledge_config(self, knowledge_name: str) -> Dict[str, Any]:
        path: Path = Path(self.__server_config["knowledge"][knowledge_name]["path"])
        
        return YMLLoader.load(path)

    def get_knowledge_base_dir(self) -> Path:
        return Path(self.__server_config["knowledge"]["base_directory"])

    def get_server_data(self) -> ServerData:
        return self.__server_config["server"]

    def load_rules_config(self) -> RulesConfigSchema:
        return self.__load_knowledge_config(self.__server_config, "rules")

    def load_skills_config(self) -> SkillsConfigSchema:
        return self.__load_knowledge_config(self.__server_config, "skills")

    def load_agents_config(self) -> AgentsConfigSchema:
        return self.__load_knowledge_config(self.__server_config, "agents")