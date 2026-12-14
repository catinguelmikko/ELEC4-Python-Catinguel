
# Name: Mikko Catinguel
# Section: IV-BSIT C
# Activity: P6 - Recursion Toolkit
# Date: December 14, 2026
# Reference: ChatGPT-assisted practice example


# Base case: n is 0 or 1.
# Recursive call: factorial(n - 1).
def factorial(n):
    if n <= 1:
        return 1

    return n * factorial(n - 1)


# Base case: n is 0 or 1.
# Recursive call: fibonacci(n - 1) and fibonacci(n - 2).
def fibonacci(n):
    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: n is 0.
# Recursive call: sum_numbers(n - 1).
def sum_numbers(n):
    if n == 0:
        return 0

    return n + sum_numbers(n - 1)


# Base case: the list is empty or the target is found.
# Recursive call: search the remaining list.
def search(items, target):
    if not items:
        return False

    if items[0] == target:
        return True

    return search(items[1:], target)


def get_number(prompt, maximum=100):
    while True:
        try:
            number = int(input(prompt))

            if number < 0 or number > maximum:
                print(f"Enter a number from 0 to {maximum}.")
                continue

            return number

        except ValueError:
            print("Invalid input. Enter a whole number.")


def get_items():
    while True:
        try:
            items = list(
                map(int, input("Enter numbers separated by spaces: ").split())
            )

            if not items or len(items) > 100:
                print("Enter 1 to 100 numbers.")
                continue

            return items

        except ValueError:
            print("Invalid input. Enter whole numbers only.")


def get_target():
    while True:
        try:
            return int(input("Enter target number: "))

        except ValueError:
            print("Invalid input. Enter a whole number.")


def main():
    print("=" * 45)
    print("MIKKO CATINGUEL")
    print("IV-BSIT C")
    print("P6 - RECURSION TOOLKIT")
    print("=" * 45)

    while True:
        print("\n1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of numbers")
        print("4. Recursive search")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            n = get_number("Enter a number: ")
            print(f"Factorial of {n}: {factorial(n)}")

        elif choice == "2":
            n = get_number("Enter a number: ", 30)

            print(f"Fibonacci({n}): {fibonacci(n)}")

            sequence = [fibonacci(i) for i in range(n)]
            print(f"First {n} terms: {sequence}")

        elif choice == "3":
            n = get_number("Enter a number: ")
            print(f"Sum from 1 to {n}: {sum_numbers(n)}")

        elif choice == "4":
            items = get_items()
            target = get_target()

            result = search(items, target)

            print(f"Numbers: {items}")
            print(f"Search result: {result}")

            if result:
                print("Target found.")
            else:
                print("Target not found.")

        elif choice == "5":
            print("Thank you for using the Recursion Toolkit!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
