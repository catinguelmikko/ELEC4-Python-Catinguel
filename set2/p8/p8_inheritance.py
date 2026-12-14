
# Name: Mikko Catinguel
# Section: IV-BSIT C
# Activity: P8 - Inheritance and Polymorphism
# Date: December 14, 2026
# Reference: ChatGPT-assisted practice example


class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name}.")
        print(f"I am {self.age} years old.")


class Student(Person):

    def __init__(self, name, age, course, section):
        super().__init__(name, age)
        self.course = course
        self.section = section

    def introduce(self):
        print("Role: Student")
        super().introduce()
        print(f"Course: {self.course}")
        print(f"Section: {self.section}")


class Teacher(Person):

    def __init__(self, name, age, subject, department):
        super().__init__(name, age)
        self.subject = subject
        self.department = department

    def introduce(self):
        print("Role: Teacher")
        super().introduce()
        print(f"Subject: {self.subject}")
        print(f"Department: {self.department}")


def main():

    print("=" * 45)
    print("MIKKO CATINGUEL")
    print("IV-BSIT C")
    print("P8 - INHERITANCE AND POLYMORPHISM")
    print("=" * 45)

    student1 = Student(
        "Carlos Mendoza", 21,
        "BS Information Technology", "IV-BSIT C"
    )

    student2 = Student(
        "Andrea Garcia", 22,
        "BS Information Technology", "IV-BSIT C"
    )

    teacher1 = Teacher(
        "Robert Villanueva", 35,
        "Python Programming", "IT Department"
    )

    people = [student1, student2, teacher1]

    print("\n--- PERSONAL INTRODUCTIONS ---")

    for person in people:
        person.introduce()
        print("-" * 40)

    print(f"Total persons: {len(people)}")


if __name__ == "__main__":
    main()


# Reflection guide:
# Explain how Student and Teacher inherit from Person.
# Describe why super().__init__() is used.
# Explain how introduce() is overridden.
# Describe how the loop demonstrates polymorphism.
# Replace these prompts with your own 3-5 sentences.