from dataclasses import dataclass


@dataclass
class Note:
    title: str
    body: str


def format_note(note: Note) -> str:
    return f"{note.title}: {note.body}"
