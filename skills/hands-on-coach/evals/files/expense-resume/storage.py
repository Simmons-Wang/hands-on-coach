import json
from pathlib import Path


def load_expenses(path):
    file = Path(path)
    if not file.exists():
        return []
    return json.loads(file.read_text(encoding="utf-8"))


def save_expenses(path, expenses):
    raise NotImplementedError("TODO: write expenses back to disk")
