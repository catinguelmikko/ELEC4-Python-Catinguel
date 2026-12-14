 # Practice example for Mikko Catinguel | IV-BSIT C (verify section)
# P2 - Custom module | December 11, 2026
# AI-assisted learning example: ChatGPT. Study, adapt and test independently.

def calculate_average(grades):
    return sum(grades) / len(grades)

def determine_status(grades):
    return 'PASSED' if calculate_average(grades) >= 75 else 'FAILED'

def get_highest(grades):
    return max(grades)

def get_lowest(grades):
    return min(grades)
