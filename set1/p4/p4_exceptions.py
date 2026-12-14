# Practice example for Mikko Catinguel | IV-BSIT C (verify section)
# P4 - Exceptions | December 11, 2026
# AI-assisted learning example: ChatGPT. Study, adapt and test independently.

from pathlib import Path

def divide():
    try:
        numerator = float(input('Numerator: '))
        denominator = float(input('Denominator: '))
        result = numerator / denominator
    except ValueError:
        print('Enter numeric values.')
    except ZeroDivisionError:
        print('Cannot divide by zero.')
    else:
        print(f'Result: {result:g}')
    finally:
        print('Division attempt finished.')

def open_file():
    name = input('File name: ').strip()
    try:
        with open(Path(__file__).parent / name, encoding='utf-8') as file:
            print(file.read())
    except FileNotFoundError:
        print('File not found.')
    except (OSError, UnicodeError) as error:
        print(f'Unable to read file: {error}')

def main():
    print('Mikko Catinguel | P4 - Safe Menu')
    while True:
        print('\n1. Divide\n2. Open file\n3. Exit')
        choice = input('Choice: ')
        if choice == '1': divide()
        elif choice == '2': open_file()
        elif choice == '3': break
        else: print('Invalid menu choice.')

if __name__ == '__main__':
    main()
