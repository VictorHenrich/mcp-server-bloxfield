from pathlib import Path
from typing import Any, Dict, Union
import yaml


class YMLLoader:
    @staticmethod
    def load(filename: Union[str, Path]) -> Dict[str, Any]:
        file_path: Path = Path(filename).resolve()
        
        if not file_path.is_file():
            raise FileNotFoundError(file_path)

        with file_path.open("r", encoding="utf-8") as file:
            data = yaml.safe_load(file)

        if not isinstance(data, dict):
            raise ValueError(
                f"Configuração inválida: {filename}"
            )

        return data