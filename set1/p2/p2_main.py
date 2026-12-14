# Practice example for Mikko Catinguel | IV-BSIT C (verify section)
# P2 - Modules | December 11, 2026
# AI-assisted learning example: ChatGPT. Study, adapt and test independently.

import student_utils
from student_utils import get_highest, get_lowest
from datetime import datetime

def main():
    print('Mikko Catinguel | P2 - Grade Report')
    name = input('Student name: ')
    while True:
        try:
            grades = [float(x) for x in input('Grades separated by spaces: ').split()]
            if not grades or not all(0 <= x <= 100 for x in grades):
                raise ValueError
            break
        except ValueError:
            print('Enter at least one numeric grade from 0 to 100.')
    print(f'Student: {name}')
    print('Generated:', datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
    print(f'Average: {student_utils.calculate_average(grades):.2f}')
    print('Highest:', get_highest(grades))
    print('Lowest:', get_lowest(grades))
    print('Status:', student_utils.determine_status(grades))

if __name__ == '__main__':
    main()
