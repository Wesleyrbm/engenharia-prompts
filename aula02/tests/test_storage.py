import os
import json
import pytest
from notas_cli.models import Student
from notas_cli.storage import Storage

@pytest.fixture
def temp_storage(tmp_path):
    file_path = tmp_path / "test_students.json"
    return Storage(str(file_path))

def test_save_and_get_student(temp_storage):
    student = Student(name="João", grades=[8.0, 7.0])
    temp_storage.save_student(student)
    
    retrieved = temp_storage.get_student("João")
    assert retrieved is not None
    assert retrieved.name == "João"
    assert retrieved.grades == [8.0, 7.0]

def test_get_nonexistent_student(temp_storage):
    assert temp_storage.get_student("Inexistente") is None

def test_list_students(temp_storage):
    s1 = Student(name="Alice", grades=[10.0])
    s2 = Student(name="Bob", grades=[5.0])
    temp_storage.save_student(s1)
    temp_storage.save_student(s2)
    
    students = temp_storage.list_students()
    assert len(students) == 2
    names = [s.name for s in students]
    assert "Alice" in names
    assert "Bob" in names
