import pytest
from notas_cli.models import Student
from notas_cli.logic import add_grade, calculate_average, determine_status

def test_add_grade_limit():
    student = Student(name="Test")
    add_grade(student, 8.0)
    add_grade(student, 7.0)
    add_grade(student, 6.0)
    with pytest.raises(ValueError, match="Maximum of 3 grades allowed"):
        add_grade(student, 5.0)

def test_calculate_weighted_average():
    # (10*2 + 8*3 + 6*5) / 10 = (20 + 24 + 30) / 10 = 7.4
    student = Student(name="Test", grades=[10.0, 8.0, 6.0])
    assert calculate_average(student) == pytest.approx(7.4)

def test_calculate_average_partial():
    student = Student(name="Test", grades=[10.0, 8.0])
    assert calculate_average(student) == 9.0

def test_calculate_average_empty():
    student = Student(name="Empty")
    assert calculate_average(student) == 0.0

def test_determine_status_no_grades():
    student = Student(name="Empty")
    assert determine_status(student) == "Pendente"

def test_determine_status_less_than_3_grades():
    student = Student(name="Partial", grades=[10.0, 10.0])
    assert determine_status(student) == "Pendente"

def test_determine_status_approved():
    # (10*2 + 10*3 + 10*5) / 10 = 10.0
    student = Student(name="Pass", grades=[10.0, 10.0, 10.0])
    assert determine_status(student) == "Aprovado"

def test_determine_status_exam():
    # (5*2 + 6*3 + 7*5) / 10 = (10 + 18 + 35) / 10 = 6.3
    student = Student(name="Exam", grades=[5.0, 6.0, 7.0])
    assert determine_status(student) == "Exame"

def test_determine_status_reprovado():
    # (4*2 + 4*3 + 4*5) / 10 = 4.0
    student = Student(name="Fail", grades=[4.0, 4.0, 4.0])
    assert determine_status(student) == "Reprovado"
