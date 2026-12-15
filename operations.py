"""Pure student-management operations: no input(), print(), or file access."""

from models import Student


def add_student(students, student):
    if student.student_id in students:
        return False, "A student with that ID already exists."
    students[student.student_id] = student
    return True, "Student added successfully."


def list_students(students):
    return sorted(students.values(), key=lambda student: student.student_id.casefold())


def search_student(students, search_term, by="id"):
    term = str(search_term).strip()
    if not term:
        return []
    if by == "id":
        student = students.get(term)
        return [student] if student else []
    if by == "name":
        return [student for student in students.values()
                if term.casefold() in student.name.casefold()]
    return []


def update_student(students, student_id, name=None, marks=None):
    student = students.get(str(student_id).strip())
    if student is None:
        return False, "Student ID was not found."
    try:
        # Validate all proposed values before changing the existing record.
        new_name = student.name if name is None else name
        new_marks = student.marks if marks is None else marks
        candidate = Student(student.student_id, new_name, new_marks)
    except ValueError as error:
        return False, str(error)
    student.name = candidate.name
    student.marks = candidate.marks
    return True, "Student updated successfully."


def delete_student(students, student_id):
    key = str(student_id).strip()
    if key not in students:
        return False, "Student ID was not found."
    del students[key]
    return True, "Student deleted successfully."


def get_statistics(students, pass_mark=40):
    if not students:
        return {
            "count": 0, "average": None, "highest": None,
            "lowest": None, "passed": 0, "failed": 0
        }
    marks = [student.marks for student in students.values()]
    passed = sum(mark >= pass_mark for mark in marks)
    count = len(marks)
    return {
        "count": count,
        "average": sum(marks) / count,
        "highest": max(marks),
        "lowest": min(marks),
        "passed": passed,
        "failed": count - passed
    }
