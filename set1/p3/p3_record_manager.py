# Practice example for Mikko Catinguel | IV-BSIT C (verify section)
# P3 - Lists and sets | December 11, 2026
# AI-assisted learning example: ChatGPT. Study, adapt and test independently.

def add_student(names, keys):
    name = input('Full name: ').strip()
    key = name.casefold()
    if not name:
        print('Name is required.')
    elif key in keys:
        print('Student already exists.')
    else:
        names.append(name)
        keys.add(key)
        print('Student added.')

def remove_student(names, keys):
    key = input('Full name to remove: ').strip().casefold()
    if key not in keys:
        print('Student not found.')
        return
    match = next(name for name in names if name.casefold() == key)
    names.remove(match)
    keys.remove(key)
    print('Student removed.')

def search_students(names):
    query = input('Search name: ').strip().casefold()
    matches = [name for name in names if query in name.casefold()]
    print('Matches:', ', '.join(matches) if matches else 'None')

def display_students(names):
    for number, name in enumerate(sorted(names, key=str.casefold), 1):
        print(f'{number}. {name}')
    print(f'Total students: {len(names)}')

def main():
    print('Mikko Catinguel | P3 - Student Records')
    names, keys = [], set()
    while True:
        print('\n1. Add\n2. Remove\n3. Search\n4. Display\n5. Exit')
        choice = input('Choice: ')
        if choice == '1': add_student(names, keys)
        elif choice == '2': remove_student(names, keys)
        elif choice == '3': search_students(names)
        elif choice == '4': display_students(names)
        elif choice == '5': break
        else: print('Invalid choice.')

if __name__ == '__main__':
    main()

# Reflection prompts: Write 3-5 sentences in your own words.
# Why is names a list? Why is keys a set?
# How does casefold() help prevent duplicates?
