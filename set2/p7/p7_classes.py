
# Name: Mikko Catinguel
# Section: IV-BSIT C
# Activity: P7 - Student Management System with Classes
# Date: December 14, 2026
# Reference: ChatGPT-assisted practice example


class Subject:

    def __init__(self, code, title):
        self.code = code
        self.title = title

    def display(self):
        print(f"Subject: {self.code} - {self.title}")


class Student:

    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = 0
        self.set_grade(grade)

    def get_grade(self):
        return self.__grade

    def set_grade(self, grade):
        if isinstance(grade, (int, float)) and 0 <= grade <= 100:
            self.__grade = grade
            return True

        print("Invalid grade. Grade must be from 0 to 100.")
        return False

    def update_info(self, new_name, new_grade):
        if self.set_grade(new_grade):
            self.name = new_name
            print("Student information updated successfully.")
        else:
            print("Update rejected.")

    def display(self):
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Grade: {self.get_grade():.2f}")

        if self.get_grade() >= 75:
            print("Status: PASSED")
        else:
            print("Status: FAILED")

        print("-" * 40)


class Section:

    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        print(f"\nSection: {self.section_name}")
        self.subject.display()
        print("=" * 40)

        for student in self.students:
            student.display()

        print(f"Total students: {len(self.students)}")


def main():

    print("=" * 45)
    print("MIKKO CATINGUEL")
    print("IV-BSIT C")
    print("P7 - STUDENT MANAGEMENT SYSTEM")
    print("=" * 45)

    subject = Subject("ELEC4", "Python Programming")

    student1 = Student("202601", "Carlos Mendoza", 91)
    student2 = Student("202602", "Andrea Garcia", 95)
    student3 = Student("202603", "Rafael Aquino", 87)

    section = Section("IV-BSIT C", subject)

    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    print("\n--- ORIGINAL STUDENT RECORDS ---")
    section.display_students()

    print("\n--- UPDATE STUDENT INFORMATION ---")
    student3.update_info("Rafael James Aquino", 96)
    student3.display()

    print("\n--- INVALID GRADE VALIDATION ---")
    student3.set_grade(110)

    print(f"Current grade: {student3.get_grade():.2f}")

    print("\n--- UPDATED STUDENT RECORDS ---")
    section.display_students()


if __name__ == "__main__":
    main()
