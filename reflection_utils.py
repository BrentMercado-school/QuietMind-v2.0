from datetime import datetime

#MAIN FUNCTIONS
def save_reflection(filename, text):
    try:
        if text.strip() == "":
            print("Cannot save an empty reflection")
            return

        with open(filename, 'a') as f:
            now = datetime.now()
            timestamp = now.strftime("[%Y-%m-%d %H:%M]")
            f.write(f"{timestamp} {text}\n")

        print("Saving your reflection...\nReflection saved successfully!\n")

    except ValueError as ve:
        print(f"Validation Error: {ve}")

    except PermissionError:
        print("Error: You do not have permission to write to this file.")

    except Exception as e:
        print(f"An unexpected error occurred: {e}")

def read_reflection(filename):
    try:
        with open(filename, 'r') as f:
            reflections = f.readlines()
            return reflections

    except FileNotFoundError:
        print("No reflections found yet. Starting with an empty file.")
        return []

    except Exception as e:
        print(f"An unexpected error occurred while reading the file: {e}")
        return []

def search_reflection(keyword, reflections_list):
    try:
        if not keyword.strip():
            print("Error: Keyword cannot be empty.")
            return []

        founded_reflections = [
            reflection for reflection in reflections_list
            if keyword.lower() in reflection.lower()
        ]

        if not founded_reflections:
            print("No matches found.")
            return []

        return founded_reflections
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

#HELPER
def display_menu():
    print("---------------------------------\n\tQUIETMIND REFLECTION LOG")
    print("---------------------------------")
    print("1. Add a New Reflection")
    print("2. View All Reflections")
    print("3. Search Reflections")
    print("4. Exit")

def get_input():
    try:
        choice = int(input("Choose an option: "))
        if choice < 1 or choice > 4:
            print("Invalid choice. Please enter a number between 1 and 4\n")
        return choice
    except ValueError:
        print("Invalid choice. Please enter a number between 1 and 4\n")
