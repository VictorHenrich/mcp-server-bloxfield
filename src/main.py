import logging
from typing import List, Dict, Optional
from pathlib import Path

from controllers.agents import AgentsController
from controllers.rules import RulesController
from controllers.skills import SkillsController
from core.server import Server
from schemas.knowledge_config import KnowledgeItemConfigSchema
from schemas.server_config import ServerData
from services.config_server import ConfigServerService
from services.knowledge import KnowledgeService

config_service: ConfigServerService = ConfigServerService()

server_data: ServerData = config_service.get_server_data()

server: Server = Server(
    name=server_data["name"],
    host=server_data["host"],
    port=server_data["port"],
    transport=server_data["transport"],
)

knowledge_base_dir: Path = config_service.get_knowledge_base_dir()

permissions: Dict[str, bool] = {
    "rules": config_service.is_knowledge_enabled("rules"),
    "skills": config_service.is_knowledge_enabled("skills"),
    "agents": config_service.is_knowledge_enabled("agents"),
}


@server.register_tool(enabled=permissions["rules"])
def search_rules(
    query: str = "",
    enabled: Optional[bool] = True,
) -> List[KnowledgeItemConfigSchema]:
    rules = RulesController(
        KnowledgeService(
            config_service.load_rules_config()["rules"],
            knowledge_base_dir,
        )
    )
    return rules.search(query=query, enabled=enabled)


@server.register_tool(enabled=permissions["rules"])
def load_rule(id: str) -> str:
    rules = RulesController(
        KnowledgeService(
            config_service.load_rules_config()["rules"],
            knowledge_base_dir,
        )
    )
    return rules.load(id)


@server.register_tool(enabled=permissions["skills"])
def search_skills(
    query: str = "",
    enabled: Optional[bool] = True,
) -> List[KnowledgeItemConfigSchema]:
    skills = SkillsController(
        KnowledgeService(
            config_service.load_skills_config()["skills"],
            knowledge_base_dir,
        )
    )
    return skills.search(query=query, enabled=enabled)


@server.register_tool(enabled=permissions["skills"])
def load_skill(id: str) -> str:
    skills = SkillsController(
        KnowledgeService(
            config_service.load_skills_config()["skills"],
            knowledge_base_dir,
        )
    )
    return skills.load(id)


@server.register_tool(enabled=permissions["agents"])
def search_agents(
    query: str = "",
    enabled: Optional[bool] = True,
) -> List[KnowledgeItemConfigSchema]:
    agents = AgentsController(
        KnowledgeService(
            config_service.load_agents_config()["agents"],
            knowledge_base_dir,
        )
    )

    return agents.search(query=query, enabled=enabled)


@server.register_tool(enabled=permissions["agents"])
def load_agent(id: str) -> str:
    agents = AgentsController(
        KnowledgeService(
            config_service.load_agents_config()["agents"],
            knowledge_base_dir,
        )
    )
    return agents.load(id)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)

    server.start()
