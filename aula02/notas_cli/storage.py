import json
import os
from typing import Dict
from notas_cli.models import Student

class Storage:
    def __init__(self, filepath: str):
        self.filepath = filepath

    def _load_data(self) -> Dict[str, dict]:
        if not os.path.exists(self.filepath):
            return {}
        try:
            with open(self.filepath, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return {}

    def _save_data(self, data: Dict[str, dict]):
        with open(self.filepath, 'w') as f:
            json.dump(data, f, indent=4)

    def save_student(self, student: Student):
        data = self._load_data()
        data[student.name] = {
            "name": student.name,
            "grades": student.grades
        }
        self._save_data(data)

    def get_student(self, name: str) -> Student:
        data = self._load_data()
        if name in data:
            s_data = data[name]
            return Student(name=s_data["name"], grades=s_data["grades"])
        return None

    def list_students(self) -> list[Student]:
        data = self._load_data()
        return [Student(name=s["name"], grades=s["grades"]) for s in data.values()]
