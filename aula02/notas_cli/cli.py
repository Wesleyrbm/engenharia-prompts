import argparse
import sys
from notas_cli.models import Student
from notas_cli.storage import Storage
from notas_cli.logic import add_grade, calculate_average, determine_status

DATA_FILE = "data/students.json"

def main():
    storage = Storage(DATA_FILE)
    parser = argparse.ArgumentParser(description="CLI de Notas de Alunos")
    subparsers = parser.add_subparsers(dest="command", help="Comandos")

    # Command: add
    parser_add = subparsers.add_parser("add", help="Cadastrar novo aluno")
    parser_add.add_argument("name", type=str, help="Nome do aluno")

    # Command: grade
    parser_grade = subparsers.add_parser("grade", help="Lançar uma avaliação")
    parser_grade.add_argument("name", type=str, help="Nome do aluno")
    parser_grade.add_argument("value", type=float, help="Valor da nota")

    # Command: list
    subparsers.add_parser("list", help="Listar todos os alunos")

    # Command: view
    parser_view = subparsers.add_parser("view", help="Ver detalhes de um aluno")
    parser_view.add_argument("name", type=str, help="Nome do aluno")

    args = parser.parse_args()

    if args.command == "add":
        if storage.get_student(args.name):
            print(f"Erro: Aluno '{args.name}' já cadastrado.")
            sys.exit(1)
        new_student = Student(name=args.name)
        storage.save_student(new_student)
        print(f"Aluno '{args.name}' cadastrado com sucesso.")

    elif args.command == "grade":
        student = storage.get_student(args.name)
        if not student:
            print(f"Erro: Aluno '{args.name}' não encontrado.")
            sys.exit(1)
        try:
            add_grade(student, args.value)
            storage.save_student(student)
            print(f"Nota {args.value} lançada para '{args.name}'.")
        except ValueError as e:
            print(f"Erro: {e}")
            sys.exit(1)

    elif args.command == "list":
        students = storage.list_students()
        if not students:
            print("Nenhum aluno cadastrado.")
        else:
            print(f"{'Nome':<20} | {'Média':<6} | {'Situação':<10}")
            print("-" * 40)
            for s in students:
                avg = calculate_average(s)
                status = determine_status(s)
                print(f"{s.name:<20} | {avg:<6.2f} | {status:<10}")

    elif args.command == "view":
        student = storage.get_student(args.name)
        if not student:
            print(f"Erro: Aluno '{args.name}' não encontrado.")
            sys.exit(1)
        avg = calculate_average(student)
        status = determine_status(student)
        print(f"Aluno: {student.name}")
        print(f"Notas: {student.grades}")
        print(f"Média: {avg:.2f}")
        print(f"Situação: {status}")

    else:
        parser.print_help()

if __name__ == "__main__":
    main()
