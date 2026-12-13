# Practice example for Mikko Catinguel | IV-BSIT C (verify section)
# P1 - Functions | December 11, 2026
# AI-assisted learning example: ChatGPT. Study, adapt and test independently.

PASS_MARK = 75

def read_grades():
    grades = []
    while True:
        raw = input('Grade (blank to finish): ').strip()
        if not raw:
            if grades:
                return grades
            print('Enter at least one grade.')
            continue
        try:
            grade = float(raw)
            if not 0 <= grade <= 100:
                raise ValueError
            grades.append(grade)
        except ValueError:
            print('Enter a number from 0 to 100.')

def average(grades):
    return sum(grades) / len(grades)

def highest(grades):
    return max(grades)

def lowest(grades):
    return min(grades)

def status(grades):
    return 'PASSED' if average(grades) >= PASS_MARK else 'FAILED'

def main():
    print('Mikko Catinguel | P1 - Grade Calculator')
    grades = []
    while True:
        print('\n1. Enter grades\n2. View results\n3. Exit')
        choice = input('Choice: ')
        if choice == '1':
            grades = read_grades()
        elif choice == '2':
            if not grades:
                print('Enter grades first.')
                continue
            print(f'Average: {average(grades):.2f}')
            print(f'Highest: {highest(grades):.2f}')
            print(f'Lowest: {lowest(grades):.2f}')
            print(f'Status: {status(grades)}')
        elif choice == '3':
            break
        else:
            print('Invalid choice.')

if __name__ == '__main__':
    main()

# Reflection prompts (replace with your own 3-5 sentences):
# Where is PASS_MARK defined, and which functions can access it?
# Where is the local grades variable created?
# How is passing grades as a parameter different from using a global variable?
