#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
cd "$PROJECT_DIR"

if command -v python3 >/dev/null 2>&1; then
    PYTHON_CMD="python3"
elif command -v python >/dev/null 2>&1; then
    PYTHON_CMD="python"
else
    echo "Python 3 was not found. Install Python 3.10 or newer and try again." >&2
    exit 1
fi

VENV_PYTHON="$PROJECT_DIR/.venv/bin/python"
if [ ! -x "$VENV_PYTHON" ]; then
    "$PYTHON_CMD" -m venv "$PROJECT_DIR/.venv"
fi

"$VENV_PYTHON" -m pip install -r "$PROJECT_DIR/src/requirements.txt"
exec "$VENV_PYTHON" "$PROJECT_DIR/src/main.py" "$@"
