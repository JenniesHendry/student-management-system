"""Command-line interface. All user interaction happens in this module."""

from models import Student
from storage import load_data, save_data
from operations import (
    add_student, list_students, search_student,
    update_student, delete_student, get_statistics
)

DATA_FILE = "data.json"

def read_marks(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("Please enter a valid number.")


def display_students(students):
    if not students:
        print("No students found.")
        return
    for student in list_students(students):
        print(student)


def main():
    students, warning = load_data(DATA_FILE)
    if warning:
        print("WARNING:", warning)

    while True:
        print("\\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add student")
        print("2. List students")
        print("3. Search student")
        print("4. Update student")
        print("5. Delete student")
        print("6. Statistics")
        print("0. Save and exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            student_id = input("Student ID: ").strip()
            name = input("Student name: ").strip()
            marks = read_marks("Marks (0-100): ")
            try:
                student = Student(student_id, name, marks)
                success, message = add_student(students, student)
                print(message)
                if success:
                    print(save_data(students, DATA_FILE)[1])
            except ValueError as error:
                print("Invalid student:", error)

        elif choice == "2":
            display_students(students)

        elif choice == "3":
            mode = input("Search by ID or name? ").strip().lower()
            if mode in ("id", "name"):
                term = input(f"Enter student {mode}: ").strip()
                results = search_student(students, term, mode)
                display_students(results_by_id(results))
            else:
                print("Choose either 'id' or 'name'.")

        elif choice == "4":
            student_id = input("Student ID to update: ").strip()
            if student_id not in students:
                print("Student ID was not found.")
                continue
            name = input("New name (press Enter to keep current): ").strip()
            marks_text = input("New marks (press Enter to keep current): ").strip()
            marks = None
            if marks_text:
                try:
                    marks = float(marks_text)
                except ValueError:
                    print("Marks must be a valid number.")
                    continue
            success, message = update_student(
                students, student_id, name if name else None, marks
            )
            print(message)
            if success:
                print(save_data(students, DATA_FILE)[1])

        elif choice == "5":
            student_id = input("Student ID to delete: ").strip()
            success, message = delete_student(students, student_id)
            print(message)
            if success:
                print(save_data(students, DATA_FILE)[1])

        elif choice == "6":
            stats = get_statistics(students)
            if stats["count"] == 0:
                print("No student data available for statistics.")
            else:
                print(f"Students: {stats['count']}")
                print(f"Average marks: {stats['average']:.2f}")
                print(f"Highest marks: {stats['highest']:g}")
                print(f"Lowest marks: {stats['lowest']:g}")
                print(f"Pass (40 and above): {stats['passed']}")
                print(f"Fail (below 40): {stats['failed']}")

        elif choice == "0":
            success, message = save_data(students, DATA_FILE)
            print(message)
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose a number from 0 to 6.")


def results_by_id(results):
    """Convert search results back to the dictionary shape used by display."""
    return {student.student_id: student for student in results}


if __name__ == "__main__":
    main()

