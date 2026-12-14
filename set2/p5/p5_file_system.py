
# Name: Mikko Catinguel
# Section: IV-BSIT C
# Activity: P5 - Student Information File System
# Date: December 14, 2026
# Reference: ChatGPT-assisted practice example

from pathlib import Path

FILE = Path(__file__).with_name("students.txt")


def load_students():
    students = []

    try:
        with open(FILE, "r", encoding="utf-8") as file:
            for line in file:
                student_id, name, section, average = line.strip().split("|")

                students.append({
                    "id": student_id,
                    "name": name,
                    "section": section,
                    "average": float(average)
                })

    except FileNotFoundError:
        print("No existing file. Starting with empty records.")

    return students


def save_students(students):
    with open(FILE, "w", encoding="utf-8") as file:
        for student in students:
            file.write(
                f"{student['id']}|{student['name']}|"
                f"{student['section']}|{student['average']:.2f}\n"
            )


def get_average():
    while True:
        try:
            average = float(input("General average: "))

            if not 0 <= average <= 100:
                raise ValueError

            return average

        except ValueError:
            print("Invalid average. Enter a number from 0 to 100.")


def get_text(prompt):
    while True:
        value = input(prompt).strip()

        if value and "|" not in value:
            return value

        print("Enter a valid non-empty value without |.")


def find_student(students, student_id):
    for student in students:
        if student["id"] == student_id:
            return student

    return None


def add_student(students):
    print("\n--- ADD STUDENT ---")

    student_id = get_text("Student ID: ")

    if find_student(students, student_id) is not None:
        print("Student ID already exists.")
        return

    name = get_text("Full name: ")
    section = get_text("Course and section: ")
    average = get_average()

    student = {
        "id": student_id,
        "name": name,
        "section": section,
        "average": average
    }

    with open(FILE, "a", encoding="utf-8") as file:
        file.write(
            f"{student_id}|{name}|{section}|{average:.2f}\n"
        )

    students.append(student)
    print("Student added and saved successfully.")


def display_student(student):
    print(f"Student ID: {student['id']}")
    print(f"Full name: {student['name']}")
    print(f"Course and section: {student['section']}")
    print(f"General average: {student['average']:.2f}")
    print("-" * 40)


def display_all(students):
    print("\n--- ALL STUDENT RECORDS ---")

    if not students:
        print("No student records available.")
        return

    for student in students:
        display_student(student)

    print(f"Total students: {len(students)}")


def search_student(students):
    print("\n--- SEARCH STUDENT ---")

    student_id = get_text("Enter student ID: ")
    student = find_student(students, student_id)

    if student is None:
        print("Student not found.")
    else:
        display_student(student)


def update_student(students):
    print("\n--- UPDATE STUDENT ---")

    student_id = get_text("Enter student ID: ")
    student = find_student(students, student_id)

    if student is None:
        print("Student not found.")
        return

    print("\nCurrent information:")
    display_student(student)

    name = get_text("New full name: ")
    section = get_text("New course and section: ")
    average = get_average()

    student["name"] = name
    student["section"] = section
    student["average"] = average

    save_students(students)
    print("Student information updated successfully.")


def main():
    students = load_students()

    print("=" * 45)
    print("MIKKO CATINGUEL")
    print("IV-BSIT C")
    print("P5 - STUDENT INFORMATION FILE SYSTEM")
    print("=" * 45)
    print(f"Loaded records: {len(students)}")

    while True:
        print("\n1. Add student")
        print("2. Display all students")
        print("3. Search student by ID")
        print("4. Update student information")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            display_all(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
