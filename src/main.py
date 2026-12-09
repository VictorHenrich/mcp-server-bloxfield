import logging
from typing import Any, Dict, List, Optional
from pathlib import Path

from controllers.agents import AgentsController
from controllers.project_specification import ProjectSpecificationsController
from controllers.rules import RulesController
from controllers.skills import SkillsController
from core.server import Server
from schemas.knowledge_config import KnowledgeItemConfigSchema
from schemas.project_specification import (
    ProjectSpecificationDocument,
    ProjectSpecificationSearchResult,
)
from schemas.server_config import ServerData
from services.config_server import ConfigServerService
from services.knowledge import KnowledgeService
from services.project_specification import ProjectSpecificationsService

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
    "project_specifications": config_service.is_knowledge_enabled(
        "project_specifications"
    ),
}

project_specifications_controller: ProjectSpecificationsController = (
    ProjectSpecificationsController(
        ProjectSpecificationsService(config_service.get_project_specifications_dir())
    )
)


@server.register_tool(enabled=permissions["rules"])
def search_rules(
    query: str = "",
    enabled: Optional[bool] = True,
) -> List[KnowledgeItemConfigSchema]:
    """Search rules by text and enabled state."""

    rules = RulesController(
        KnowledgeService(
            config_service.load_rules_config()["rules"],
            knowledge_base_dir,
        )
    )
    return rules.search(query=query, enabled=enabled)


@server.register_tool(enabled=permissions["rules"])
def load_rule(id: str) -> str:
    """Load a rule by its ID."""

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
    """Search skills by text and enabled state."""

    skills = SkillsController(
        KnowledgeService(
            config_service.load_skills_config()["skills"],
            knowledge_base_dir,
        )
    )
    return skills.search(query=query, enabled=enabled)


@server.register_tool(enabled=permissions["skills"])
def load_skill(id: str) -> str:
    """Load a skill by its ID."""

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
    """Search agents by text and enabled state."""

    agents = AgentsController(
        KnowledgeService(
            config_service.load_agents_config()["agents"],
            knowledge_base_dir,
        )
    )

    return agents.search(query=query, enabled=enabled)


@server.register_tool(enabled=permissions["agents"])
def load_agent(id: str) -> str:
    """Load an agent by its ID."""

    agents = AgentsController(
        KnowledgeService(
            config_service.load_agents_config()["agents"],
            knowledge_base_dir,
        )
    )
    return agents.load(id)


@server.register_tool(enabled=permissions["project_specifications"])
def create_project_specification(
    project_id: str,
    category: str,
    specification_id: str,
    name: str,
    content: str,
    version: str = "1.0",
    status: str = "draft",
    tags: Optional[List[str]] = None,
    dependencies: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """Create a Markdown project specification without replacing existing files."""

    return project_specifications_controller.create(
        project_id=project_id,
        category=category,
        specification_id=specification_id,
        name=name,
        content=content,
        version=version,
        status=status,
        tags=tags,
        dependencies=dependencies,
    )


@server.register_tool(enabled=permissions["project_specifications"])
def read_project_specification(
    project_id: str,
    category: str,
    specification_id: str,
) -> ProjectSpecificationDocument:
    """Read a project specification by project, category and ID."""

    return project_specifications_controller.read(
        project_id=project_id,
        category=category,
        specification_id=specification_id,
    )


@server.register_tool(enabled=permissions["project_specifications"])
def search_project_specifications(
    project_id: str,
    query: str = "",
    category: Optional[str] = None,
    status: Optional[str] = None,
    tag: Optional[str] = None,
    limit: int = 20,
) -> List[ProjectSpecificationSearchResult]:
    """Search specifications by content and metadata."""

    return project_specifications_controller.search(
        project_id=project_id,
        query=query,
        category=category,
        status=status,
        tag=tag,
        limit=limit,
    )


def project_specification_resource(
    project_id: str,
    category: str,
    specification_id: str,
) -> str:
    """Expose a project specification as an MCP resource."""

    specification: ProjectSpecificationDocument = (
        project_specifications_controller.read(
            project_id=project_id,
            category=category,
            specification_id=specification_id,
        )
    )
    return specification["content"]


if permissions["project_specifications"]:
    server.resource("project-spec://{project_id}/{category}/{specification_id}")(
        project_specification_resource
    )


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)

    server.start()
