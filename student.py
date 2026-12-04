from dataclasses import dataclass, field


@dataclass
class Student:
    student_id: str
    name: str
    grades: list[float] = field(default_factory=list)

    def add_grade(self, grade: float) -> None:
        if not 0 <= grade <= 100:
            raise ValueError("Grade must be between 0 and 100.")
        self.grades.append(grade)

    @property
    def average(self) -> float | None:
        if not self.grades:
            return None
        return sum(self.grades) / len(self.grades)