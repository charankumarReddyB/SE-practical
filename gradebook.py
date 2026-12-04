from student import Student


class Gradebook:
    def __init__(self) -> None:
        self._students: dict[str, Student] = {}

    def add_student(self, student: Student) -> None:
        if student.student_id in self._students:
            raise ValueError(f"Student ID already exists: {student.student_id}")
        self._students[student.student_id] = student

    def record_grade(self, student_id: str, grade: float) -> None:
        try:
            student = self._students[student_id]
        except KeyError as error:
            raise ValueError(f"Unknown student ID: {student_id}") from error
        student.add_grade(grade)

    def get_student(self, student_id: str) -> Student:
        try:
            return self._students[student_id]
        except KeyError as error:
            raise ValueError(f"Unknown student ID: {student_id}") from error

    @property
    def students(self) -> tuple[Student, ...]:
        return tuple(self._students.values())

    @property
    def class_average(self) -> float | None:
        grades = [grade for student in self._students.values() for grade in student.grades]
        if not grades:
            return None
        return sum(grades) / len(grades)