import re
import unicodedata
from pathlib import Path
from typing import Any, Dict, List, Optional

from core.yml_loader import YMLLoader
from schemas.project_specification import (
    ProjectSpecificationDocument,
    ProjectSpecificationSearchResult,
)


class ProjectSpecificationsService:
    CATEGORIES = {
        "overview",
        "specifications",
        "systems",
        "architecture",
        "decisions",
        "tasks",
    }

    STATUSES = {"draft", "active", "planned", "accepted", "deprecated"}

    TYPES = {
        "overview": "project",
        "specifications": "specification",
        "systems": "system_specification",
        "architecture": "architecture",
        "decisions": "decision",
        "tasks": "task",
    }

    SLUG_PATTERN = re.compile(r"[a-z0-9][a-z0-9-]*\Z")

    def __init__(self, specifications_directory: Path) -> None:
        self.__specifications_directory: Path = specifications_directory.resolve()

    def create(
        self,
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
        self.__validate_slug(project_id, "project_id")

        self.__validate_slug(specification_id, "specification_id")

        self.__validate_category(category)

        if not name.strip():
            raise ValueError("name cannot be empty")

        if not content.strip():
            raise ValueError("content cannot be empty")

        if not version.strip():
            raise ValueError("version cannot be empty")

        if status not in self.STATUSES:
            raise ValueError(f"Unsupported specification status: {status}")

        normalized_tags: List[str] = self.__normalize_values(tags, "tags")

        normalized_dependencies: List[str] = self.__normalize_values(
            dependencies,
            "dependencies",
        )

        for dependency in normalized_dependencies:
            self.__validate_slug(dependency, "dependency")

        metadata: Dict[str, Any] = {
            "id": specification_id,
            "project": project_id,
            "name": name.strip(),
            "type": self.TYPES[category],
            "category": category,
            "version": version.strip(),
            "status": status,
            "tags": normalized_tags,
            "dependencies": normalized_dependencies,
        }

        project_directory: Path = self.__resolve_under_root(
            self.__specifications_directory / project_id
        )

        category_directory: Path = self.__resolve_under_root(
            project_directory / category
        )

        category_directory.mkdir(parents=True, exist_ok=True)

        category_directory = self.__resolve_under_root(category_directory)

        filename: Path = self.__resolve_under_root(
            category_directory / f"{specification_id}.md"
        )

        front_matter: str = YMLLoader.dumps(metadata).strip()

        with filename.open(mode="x", encoding="utf-8", newline="\n") as file:
            file.write(f"---\n{front_matter}\n---\n\n{content.strip()}\n")

        return {
            "metadata": metadata,
            "path": filename.relative_to(self.__specifications_directory).as_posix(),
        }

    def read(
        self,
        project_id: str,
        category: str,
        specification_id: str,
    ) -> ProjectSpecificationDocument:
        self.__validate_slug(project_id, "project_id")

        self.__validate_slug(specification_id, "specification_id")

        self.__validate_category(category)

        filename: Path = self.__resolve_under_root(
            self.__specifications_directory
            / project_id
            / category
            / f"{specification_id}.md"
        )

        if not filename.is_file():
            raise FileNotFoundError(filename)

        return self.__parse_document(filename, project_id, category, specification_id)

    def search(
        self,
        project_id: str,
        query: str = "",
        category: Optional[str] = None,
        status: Optional[str] = None,
        tag: Optional[str] = None,
        limit: int = 20,
    ) -> List[ProjectSpecificationSearchResult]:
        self.__validate_slug(project_id, "project_id")

        if category is not None:
            self.__validate_category(category)

        if status is not None and status not in self.STATUSES:
            raise ValueError(f"Unsupported specification status: {status}")

        if limit < 1 or limit > 100:
            raise ValueError("limit must be between 1 and 100")

        project_directory: Path = self.__resolve_under_root(
            self.__specifications_directory / project_id
        )

        if not project_directory.is_dir():
            return []

        normalized_query: str = self.__normalize_text(query.strip())

        normalized_tag: Optional[str] = self.__normalize_text(tag) if tag else None

        results: List[ProjectSpecificationSearchResult] = []

        for filename in sorted(project_directory.rglob("*.md")):
            resolved_filename: Path = self.__resolve_under_root(filename)

            relative_path: Path = resolved_filename.relative_to(project_directory)

            if len(relative_path.parts) != 2:
                continue

            document_category: str = relative_path.parts[0]

            specification_id: str = resolved_filename.stem

            if document_category not in self.CATEGORIES:
                continue

            if category is not None and document_category != category:
                continue

            document: ProjectSpecificationDocument = self.__parse_document(
                resolved_filename,
                project_id,
                document_category,
                specification_id,
            )

            metadata = document["metadata"]

            if status is not None and metadata["status"] != status:
                continue

            if normalized_tag and normalized_tag not in [
                self.__normalize_text(value) for value in metadata["tags"]
            ]:
                continue

            searchable_text: str = self.__normalize_text(
                " ".join(
                    [
                        metadata["id"],
                        metadata["name"],
                        " ".join(metadata["tags"]),
                        document["content"],
                    ]
                )
            )
            query_terms: List[str] = [
                term
                for term in re.findall(r"[\w-]+", normalized_query)
                if len(term) > 1
            ]

            if normalized_query and not (
                normalized_query in searchable_text
                or (
                    query_terms and all(term in searchable_text for term in query_terms)
                )
            ):
                continue

            results.append(
                {
                    "metadata": metadata,
                    "path": document["path"],
                    "excerpt": " ".join(document["content"].split())[:400],
                }
            )

            if len(results) >= limit:
                break

        return results

    def __parse_document(
        self,
        filename: Path,
        project_id: str,
        category: str,
        specification_id: str,
    ) -> ProjectSpecificationDocument:
        text: str = filename.read_text(encoding="utf-8")

        lines: List[str] = text.splitlines()

        if not lines or lines[0].strip() != "---":
            raise ValueError(f"Missing YAML front matter: {filename}")

        try:
            end_index: int = lines.index("---", 1)
        except ValueError as error:
            raise ValueError(f"Unclosed YAML front matter: {filename}") from error

        metadata: Any = YMLLoader.loads("\n".join(lines[1:end_index]))

        if not isinstance(metadata, dict):
            raise ValueError(f"Invalid YAML front matter: {filename}")

        expected_values: Dict[str, str] = {
            "id": specification_id,
            "project": project_id,
            "category": category,
            "type": self.TYPES[category],
        }

        for key, expected_value in expected_values.items():
            if metadata.get(key) != expected_value:
                raise ValueError(f"Invalid '{key}' in specification: {filename}")

        required_fields: List[str] = [
            "name",
            "version",
            "status",
        ]

        for field in required_fields:
            if not isinstance(metadata.get(field), str) or not metadata[field]:
                raise ValueError(f"Missing or invalid '{field}' in {filename}")

        if metadata["status"] not in self.STATUSES:
            raise ValueError(f"Unsupported specification status in {filename}")

        for field in ("tags", "dependencies"):
            values: Any = metadata.get(field)
            if not isinstance(values, list) or not all(
                isinstance(value, str) for value in values
            ):
                raise ValueError(f"'{field}' must be a list of strings in {filename}")

        return {
            "metadata": metadata,
            "content": "\n".join(lines[end_index + 1 :]).strip(),
            "path": filename.relative_to(self.__specifications_directory).as_posix(),
        }

    def __resolve_under_root(self, path: Path) -> Path:
        resolved_path: Path = path.resolve()

        try:
            resolved_path.relative_to(self.__specifications_directory)
        except ValueError as error:
            raise ValueError(
                f"Specification path escapes the configured directory: {path}"
            ) from error

        return resolved_path

    def __validate_category(self, category: str) -> None:
        if category not in self.CATEGORIES:
            raise ValueError(f"Unsupported specification category: {category}")

    @classmethod
    def __validate_slug(cls, value: str, field: str) -> None:
        if not cls.SLUG_PATTERN.fullmatch(value):
            raise ValueError(
                f"{field} must contain lowercase letters, digits or hyphens"
            )

    @staticmethod
    def __normalize_values(values: Optional[List[str]], field: str) -> List[str]:
        if values is None:
            return []

        if not isinstance(values, list) or not all(
            isinstance(value, str) and value.strip() for value in values
        ):
            raise ValueError(f"{field} must contain non-empty strings")

        return [value.strip() for value in values]

    @staticmethod
    def __normalize_text(value: str) -> str:
        normalized: str = unicodedata.normalize("NFKD", value)

        return "".join(
            character
            for character in normalized
            if not unicodedata.combining(character)
        ).casefold()
