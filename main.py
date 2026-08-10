import json
import os

FILE_NAME = "students.json"


def load_students():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return []


def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


def add_student():
    students = load_students()

    name = input("Student Name: ")
    age = input("Age: ")
    course = input("Course: ")
    score = input("Score: ")

    student = {
        "name": name,
        "age": age,
        "course": course,
        "score": score
    }

    students.append(student)
    save_students(students)

    print("\nStudent added successfully.\n")


def view_students():
    students = load_students()

    if len(students) == 0:
        print("\nNo students found.\n")
        return

    print("\n===== STUDENTS =====")

    for i, student in enumerate(students, start=1):
        print(f"\nStudent {i}")
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Course:", student["course"])
        print("Score:", student["score"])


def search_student():
    students = load_students()

    keyword = input("Enter student name: ").lower()

    found = False

    for student in students:
        if student["name"].lower() == keyword:
            print("\nStudent Found")
            print(student)
            found = True

    if not found:
        print("\nStudent not found.")


def delete_student():
    students = load_students()

    keyword = input("Enter student name to delete: ").lower()

    new_list = []

    deleted = False

    for student in students:
        if student["name"].lower() != keyword:
            new_list.append(student)
        else:
            deleted = True

    save_students(new_list)

    if deleted:
        print("\nStudent deleted.")
    else:
        print("\nStudent not found.")


def main():

    while True:

        print("\n==============================")
        print(" STUDENT MANAGEMENT SYSTEM")
        print("==============================")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("\nEnter choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            delete_student()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()