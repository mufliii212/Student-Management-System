import json

FILENAME = "students.json"

def load_students():
    try:
        with open(FILENAME, "r") as file:
            return json.load(file)
    except:
        return []

def save_students(students):
    with open(FILENAME, "w") as file:
        json.dump(students, file, indent=4)

def add_student(students):
    roll = input("Enter Roll Number: ")

    for student in students:
        if student["roll"] == roll:
            print("Student already exists!")
            return

    name = input("Enter Name: ")
    dept = input("Enter Department: ")

    students.append({
        "roll": roll,
        "name": name,
        "dept": dept
    })

    save_students(students)
    print("Student Added Successfully!")

def view_students(students):
    if not students:
        print("No students found.")
        return

    print("\nStudent Records")
    print("-" * 30)

    for student in students:
        print(f"Roll: {student['roll']}")
        print(f"Name: {student['name']}")
        print(f"Department: {student['dept']}")
        print("-" * 30)

def search_student(students):
    roll = input("Enter Roll Number to Search: ")

    for student in students:
        if student["roll"] == roll:
            print("\nStudent Found")
            print(student)
            return

    print("Student not found!")

def update_student(students):
    roll = input("Enter Roll Number to Update: ")

    for student in students:
        if student["roll"] == roll:
            student["name"] = input("Enter New Name: ")
            student["dept"] = input("Enter New Department: ")

            save_students(students)
            print("Student Updated Successfully!")
            return

    print("Student not found!")

def delete_student(students):
    roll = input("Enter Roll Number to Delete: ")

    for student in students:
        if student["roll"] == roll:
            students.remove(student)

            save_students(students)
            print("Student Deleted Successfully!")
            return

    print("Student not found!")

def main():
    students = load_students()

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            delete_student(students)

        elif choice == "6":
            print("Thank You!")
            break

        else:
            print("Invalid Choice!")

main()