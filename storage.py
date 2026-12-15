"""The only module permitted to read or write files."""

import json
from pathlib import Path

from models import Student


def load_data(filename="data.json"):
    """Return (student_dict, warning). Missing files mean an empty database.

    Corrupt or unreadable files are preserved; the app starts with an empty
    in-memory database and reports the problem instead of crashing.
    """
    path = Path(filename)
    if not path.exists():
        return {}, None
    try:
        with path.open("r", encoding="utf-8") as file:
            raw_data = json.load(file)
        if not isinstance(raw_data, dict):
            raise ValueError("The JSON root must be an object keyed by student ID.")
        students = {}
        for student_id, record in raw_data.items():
            if not isinstance(record, dict):
                raise ValueError(f"Invalid student record for ID {student_id!r}.")
            student = Student(
                record.get("student_id", student_id),
                record.get("name"),
                record.get("marks")
            )
            if student.student_id in students:
                raise ValueError(f"Duplicate student ID: {student.student_id}")
            students[student.student_id] = student
        return students, None
    except (json.JSONDecodeError, OSError, ValueError, TypeError) as error:
        return {}, f"Could not load {path}: {error}. The original file was left unchanged."


def save_data(students, filename="data.json"):
    """Persist a student dictionary as JSON. Return (success, message)."""
    path = Path(filename)
    try:
        payload = {student_id: student.to_dict()
                   for student_id, student in students.items()}
        temporary_path = path.with_name(path.name + ".tmp")
        with temporary_path.open("w", encoding="utf-8") as file:
            json.dump(payload, file, indent=4, ensure_ascii=False)
        temporary_path.replace(path)
        return True, "Data saved."
    except (OSError, TypeError, ValueError) as error:
        return False, f"Could not save data: {error}"
