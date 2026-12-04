from gradebook import Gradebook
from student import Student


def main() -> None:
    gradebook = Gradebook()
    gradebook.add_student(Student("S001", "Asha"))
    gradebook.add_student(Student("S002", "Ravi"))

    gradebook.record_grade("S001", 92)
    gradebook.record_grade("S001", 85)
    gradebook.record_grade("S002", 78)

    for student in gradebook.students:
        print(f"{student.name} ({student.student_id}): {student.average:.1f}")

    print(f"Class average: {gradebook.class_average:.1f}")


if __name__ == "__main__":
    main()