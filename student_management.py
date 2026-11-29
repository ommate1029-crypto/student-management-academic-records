
import json
import os

FILE_NAME = "students.json"


def load_data():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, IOError):
            print("Error loading file. Starting with empty records.")
    return []


def save_data(students):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(students, file, indent=4)
        print("Records saved successfully!")
    except IOError:
        print("Error saving records.")


def calculate_average(marks):
    return sum(marks) / len(marks)


def calculate_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"


def search_student(students, roll):
    for student in students:
        if student["roll"] == roll:
            return student
    return None


def add_student(students):
    try:
        roll = input("Enter Roll Number: ")

        if search_student(students, roll):
            print("Roll number already exists!")
            return

        name = input("Enter Student Name: ")
        marks = []

        for i in range(3):
            mark = float(input(f"Enter marks for subject {i+1}: "))
            if mark < 0 or mark > 100:
                print("Marks must be between 0 and 100.")
                return
            marks.append(mark)

        attendance = float(input("Enter attendance percentage: "))
        if attendance < 0 or attendance > 100:
            print("Attendance must be between 0 and 100.")
            return

        avg = calculate_average(marks)

        student = {
            "roll": roll,
            "name": name,
            "marks": marks,
            "average": avg,
            "grade": calculate_grade(avg),
            "attendance": attendance
        }

        students.append(student)
        save_data(students)
        print("Student added successfully!")

    except ValueError:
        print("Invalid input! Please enter numeric values for marks and attendance.")


def search_menu(students):
    roll = input("Enter Roll Number to search: ")
    student = search_student(students, roll)

    if student:
        print_student(student)
    else:
        print("Student not found.")


def update_student(students):
    roll = input("Enter Roll Number to update: ")
    student = search_student(students, roll)

    if not student:
        print("Student not found.")
        return

    try:
        name = input("Enter new name: ")
        marks = []

        for i in range(3):
            mark = float(input(f"Enter new marks for subject {i+1}: "))
            if mark < 0 or mark > 100:
                print("Marks must be between 0 and 100.")
                return
            marks.append(mark)

        attendance = float(input("Enter new attendance percentage: "))
        if attendance < 0 or attendance > 100:
            print("Attendance must be between 0 and 100.")
            return

        avg = calculate_average(marks)

        student["name"] = name
        student["marks"] = marks
        student["average"] = avg
        student["grade"] = calculate_grade(avg)
        student["attendance"] = attendance

        save_data(students)
        print("Student updated successfully!")

    except ValueError:
        print("Invalid input!")


def delete_student(students):
    roll = input("Enter Roll Number to delete: ")
    student = search_student(students, roll)

    if student:
        students.remove(student)
        save_data(students)
        print("Student deleted successfully!")
    else:
        print("Student not found.")


def print_student(student):
    print("\n----- Student Details -----")
    print("Roll Number:", student["roll"])
    print("Name:", student["name"])
    print("Marks:", student["marks"])
    print("Average:", round(student["average"], 2))
    print("Grade:", student["grade"])
    print("Attendance:", student["attendance"], "%")
    print("--------------------------")


def generate_report(students):
    if not students:
        print("No student records available.")
        return

    print("\n======= STUDENT REPORT =======")
    for student in sorted(students, key=lambda s: s["roll"]):
        print_student(student)

    print("Total Students:", len(students))
    overall_avg = sum(s["average"] for s in students) / len(students)
    print("Class Average:", round(overall_avg, 2))


def main():
    students = load_data()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Search Student")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Generate Report")
        print("6. Save Records")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            search_menu(students)
        elif choice == "3":
            update_student(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            generate_report(students)
        elif choice == "6":
            save_data(students)
        elif choice == "7":
            save_data(students)
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice! Please select from 1 to 7.")


if __name__ == "__main__":
    main()
