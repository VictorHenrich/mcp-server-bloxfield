import tempfile
import unittest
from pathlib import Path

from services.project_specification import ProjectSpecificationsService


class ProjectSpecificationsServiceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.__temporary_directory = tempfile.TemporaryDirectory()
        self.__service = ProjectSpecificationsService(
            Path(self.__temporary_directory.name)
        )

    def tearDown(self) -> None:
        self.__temporary_directory.cleanup()

    def test_create_and_read_specification(self) -> None:
        created = self.__service.create(
            project_id="roblox-fps",
            category="overview",
            specification_id="project",
            name="Visao do projeto",
            content="# Visao\n\nDescricao do projeto.",
            tags=["fps"],
        )

        specification = self.__service.read(
            project_id="roblox-fps",
            category="overview",
            specification_id="project",
        )

        self.assertEqual(
            created["path"],
            "roblox-fps/overview/project.md",
        )
        self.assertEqual(specification["metadata"]["name"], "Visao do projeto")
        self.assertIn("Descricao do projeto.", specification["content"])

    def test_create_does_not_replace_existing_specification(self) -> None:
        self.__service.create(
            project_id="roblox-fps",
            category="systems",
            specification_id="combat",
            name="Sistema de combate",
            content="Regras de combate.",
        )

        with self.assertRaises(FileExistsError):
            self.__service.create(
                project_id="roblox-fps",
                category="systems",
                specification_id="combat",
                name="Sistema de combate",
                content="Regras de combate.",
            )

    def test_search_filters_content_and_metadata(self) -> None:
        self.__service.create(
            project_id="roblox-fps",
            category="systems",
            specification_id="combat",
            name="Sistema de combate",
            content="Especificacao de combate multiplayer.",
            status="planned",
            tags=["combat"],
        )

        results = self.__service.search(
            project_id="roblox-fps",
            query="especificação combate",
            category="systems",
            status="planned",
            tag="combat",
        )

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["metadata"]["id"], "combat")

    def test_rejects_path_traversal_project_id(self) -> None:
        with self.assertRaises(ValueError):
            self.__service.create(
                project_id="../outside",
                category="overview",
                specification_id="project",
                name="Projeto",
                content="Descricao.",
            )


if __name__ == "__main__":
    unittest.main()
