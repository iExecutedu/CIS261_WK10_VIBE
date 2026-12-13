#Andy Muniz
#CIS261
#WK10 VIBE Coding

import csv
from typing import TypedDict


DATA_FILE = "student_grades.txt"


class StudentRecord(TypedDict):
    name: str
    id: str
    test1: float
    test2: float
    test3: float
    average: float
    grade: str


def calculate_average(test1: float, test2: float, test3: float) -> float:
    return (test1 + test2 + test3) / 3


def calculate_grade(average: float) -> str:
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def prompt_text(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if not value:
            print("This field cannot be empty.")
        elif "|" in value:
            print("Please do not use the | character.")
        else:
            return value


def prompt_score(test_number: int) -> float:
    while True:
        value = input(f"Enter Test {test_number} score (0-100): ").strip()
        try:
            score = float(value)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if not 0 <= score <= 100:
            print("The score must be between 0 and 100.")
            continue
        return score


def add_student(students: list[StudentRecord]) -> StudentRecord:
    name = prompt_text("Enter student name: ")
    student_id = prompt_text("Enter student ID: ")
    test1 = prompt_score(1)
    test2 = prompt_score(2)
    test3 = prompt_score(3)
    average = calculate_average(test1, test2, test3)

    student: StudentRecord = {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": calculate_grade(average),
    }
    students.append(student)
    print(
        f"Added {name}. Average: {average:.2f}; "
        f"letter grade: {student['grade']}."
    )
    return student


def display_students(students: list[StudentRecord]) -> None:
    if not students:
        print("There are no student records to display.")
        return

    name_width = max(len("Name"), *(len(student["name"]) for student in students))
    id_width = max(len("ID"), *(len(student["id"]) for student in students))
    header = (
        f"{'Name':<{name_width}}  {'ID':<{id_width}}  "
        f"{'Test 1':>7}  {'Test 2':>7}  {'Test 3':>7}  "
        f"{'Average':>7}  Grade"
    )
    print(header)
    print("-" * len(header))
    for student in students:
        print(
            f"{student['name']:<{name_width}}  {student['id']:<{id_width}}  "
            f"{student['test1']:>7.2f}  {student['test2']:>7.2f}  "
            f"{student['test3']:>7.2f}  {student['average']:>7.2f}  "
            f"{student['grade']}"
        )


def display_class_statistics(students: list[StudentRecord]) -> None:
    if not students:
        print("Class statistics are unavailable because there are no records.")
        return

    highest = max(students, key=lambda student: student["average"])
    lowest = min(students, key=lambda student: student["average"])
    class_average = sum(student["average"] for student in students) / len(students)
    print(f"Highest average: {highest['average']:.2f} ({highest['name']})")
    print(f"Lowest average:  {lowest['average']:.2f} ({lowest['name']})")
    print(f"Class average:   {class_average:.2f}")


def search_student(students: list[StudentRecord]) -> None:
    name = input("Enter the student name to search for: ").strip()
    matches = [
        student for student in students
        if student["name"].casefold() == name.casefold()
    ]
    if matches:
        display_students(matches)
    else:
        print(f"No student named {name!r} was found.")


def load_students(filename: str = DATA_FILE) -> list[StudentRecord]:
    students: list[StudentRecord] = []
    try:
        with open(filename, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file, delimiter="|")
            for line_number, row in enumerate(reader, start=1):
                if len(row) != 7:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue
                try:
                    test1, test2, test3 = (float(row[index]) for index in (2, 3, 4))
                    float(row[5])
                    if not row[0].strip() or not row[1].strip():
                        raise ValueError("Name and ID must not be empty.")
                    if not all(0 <= score <= 100 for score in (test1, test2, test3)):
                        raise ValueError("Test scores must be between 0 and 100.")
                except ValueError:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                average = calculate_average(test1, test2, test3)
                students.append(
                    {
                        "name": row[0],
                        "id": row[1],
                        "test1": test1,
                        "test2": test2,
                        "test3": test3,
                        "average": average,
                        "grade": calculate_grade(average),
                    }
                )
    except FileNotFoundError:
        print(f"No saved records found in {filename}; starting with an empty list.")
    except (OSError, UnicodeError, csv.Error) as error:
        print(f"Could not read {filename}: {error}")
    else:
        print(f"Loaded {len(students)} student record(s) from {filename}.")
    return students


def save_students(students: list[StudentRecord], filename: str = DATA_FILE) -> bool:
    try:
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file, delimiter="|", lineterminator="\n")
            for student in students:
                writer.writerow(
                    (
                        student["name"],
                        student["id"],
                        f"{student['test1']:.2f}",
                        f"{student['test2']:.2f}",
                        f"{student['test3']:.2f}",
                        f"{student['average']:.2f}",
                        student["grade"],
                    )
                )
    except (OSError, UnicodeError, csv.Error) as error:
        print(f"Could not save records to {filename}: {error}")
        return False

    print(f"Saved {len(students)} student record(s) to {filename}.")
    return True


def run_menu(students: list[StudentRecord]) -> None:
    while True:
        print("\nStudent Grade Calculator")
        print("1. Add a student")
        print("2. Display all students")
        print("3. Display class statistics")
        print("4. Search for a student")
        print("Press ESC, then Enter, to save and exit.")
        choice = input("Choose an option: ").strip()

        if choice == "\x1b":
            print("Exiting the Student Grade Calculator.")
            return
        if choice == "1":
            add_student(students)
            save_students(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            display_class_statistics(students)
        elif choice == "4":
            search_student(students)
        else:
            print("Please choose 1, 2, 3, or 4, or press ESC to exit.")


def main() -> None:
    students = load_students()
    try:
        run_menu(students)
    except EOFError:
        print("\nInput ended. Exiting the Student Grade Calculator.")
    except KeyboardInterrupt:
        print("\nInterrupted. Exiting the Student Grade Calculator.")
    finally:
        save_students(students)


if __name__ == "__main__":
    main()