import os
from pathlib import Path

DEFAULT_SERVER_CONFIG_PATH: Path = (
    Path(__file__).resolve().parent.parent / "config" / "server.yml"
)

SERVER_CONFIG_PATH: str = os.environ.get(
    "SERVER_CONFIG_PATH",
    str(DEFAULT_SERVER_CONFIG_PATH),
)
