"""Student model and field validation."""

class Student:
    """Represents one student with validated data."""

    def __init__(self, student_id, name, marks):
        self._student_id = None
        self._name = None
        self._marks = None
        self.student_id = student_id
        self.name = name
        self.marks = marks

    @property
    def student_id(self):
        return self._student_id

    @student_id.setter
    def student_id(self, value):
        value = str(value).strip()
        if not value:
            raise ValueError("Student ID cannot be empty.")
        self._student_id = value

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Student name cannot be empty.")
        self._name = value.strip()

    @property
    def marks(self):
        return self._marks

    @marks.setter
    def marks(self, value):
        if isinstance(value, bool):
            raise ValueError("Marks must be a number between 0 and 100.")
        try:
            number = float(value)
        except (TypeError, ValueError):
            raise ValueError("Marks must be a number between 0 and 100.")
        if not 0 <= number <= 100:
            raise ValueError("Marks must be between 0 and 100.")
        self._marks = number

    def to_dict(self):
        return {"student_id": self.student_id, "name": self.name, "marks": self.marks}

    def __str__(self):
        return f"ID: {self.student_id} | Name: {self.name} | Marks: {self.marks:g}"

    def __repr__(self):
        return f"Student(student_id={self.student_id!r}, name={self.name!r}, marks={self.marks!r})"
