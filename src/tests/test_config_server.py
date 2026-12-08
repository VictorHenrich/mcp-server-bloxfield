import tempfile
import unittest
from pathlib import Path

from services.config_server import ConfigServerService


class ConfigServerServiceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.__temporary_directory = tempfile.TemporaryDirectory()
        self.__root = Path(self.__temporary_directory.name)
        self.__config_path = self.__root / "server.yml"

    def tearDown(self) -> None:
        self.__temporary_directory.cleanup()

    def test_project_specifications_path_and_enabled_state_are_configurable(
        self,
    ) -> None:
        self.__config_path.write_text(
            "server: {}\n"
            "knowledge:\n"
            "  base_directory: knowledge\n"
            "  rules: {path: rules.yml, enabled: true}\n"
            "  skills: {path: skills.yml, enabled: true}\n"
            "  agents: {path: agents.yml, enabled: true}\n"
            "  project_specifications: {path: custom_specs, enabled: false}\n",
            encoding="utf-8",
        )

        config_service = ConfigServerService(self.__config_path)

        self.assertEqual(
            config_service.get_project_specifications_dir(),
            (self.__root / "knowledge" / "custom_specs").resolve(),
        )
        self.assertFalse(config_service.is_knowledge_enabled("project_specifications"))


if __name__ == "__main__":
    unittest.main()
