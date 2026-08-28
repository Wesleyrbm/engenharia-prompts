from notas_cli.models import Student

def add_grade(student: Student, grade: float):
    if len(student.grades) >= 3:
        raise ValueError("Maximum of 3 grades allowed")
    student.grades.append(grade)

def calculate_average(student: Student) -> float:
    if len(student.grades) == 3:
        weights = [2, 3, 5]
        return sum(g * w for g, w in zip(student.grades, weights)) / sum(weights)
    if not student.grades:
        return 0.0
    return sum(student.grades) / len(student.grades)

def determine_status(student: Student) -> str:
    if len(student.grades) < 3:
        return "Pendente"
    
    avg = calculate_average(student)
    if avg >= 7.0:
        return "Aprovado"
    elif avg >= 5.0:
        return "Exame"
    else:
        return "Reprovado"
