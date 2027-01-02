from pathlib import path


def load_lines(filepath):
    raw = path(filepath).read_text(encoding="utf-8")
    return [line.strip() for line in raw.splitlines() if line.strip()]
