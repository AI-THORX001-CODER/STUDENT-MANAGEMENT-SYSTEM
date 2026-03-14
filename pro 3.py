FILE_NAME = "students.txt"


def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    batch = input("Enter Batch: ")

    with open(FILE_NAME, "a") as file:
        file.write(f"{roll},{name},{batch}\n")

    print("Student added successfully!")


def view_students():
    try:
        with open(FILE_NAME, "r") as file:
            data = file.readlines()

            if not data:
                print("No student records found.")
                return

            print("Student Records:")
            for line in data:
                roll, name, batch = line.strip().split(",")
                print(f"Roll: {roll} | Name: {name} | Batch: {batch}")

    except FileNotFoundError:
        print("No student file found.")


def search_student():
    search_roll = input("Enter roll number to search: ")
    found = False

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                roll, name, batch = line.strip().split(",")
                if roll == search_roll:
                    print(f"Found → Roll: {roll}, Name: {name}, Batch: {batch}")
                    found = True
                    break

        if not found:
            print("Student not found.")

    except FileNotFoundError:
        print("No student file found.")


def update_student():
    search_roll = input("Enter roll number to update: ")
    updated = False

    try:
        with open(FILE_NAME, "r") as file:
            students = file.readlines()

        with open(FILE_NAME, "w") as file:
            for line in students:
                roll, name, batch = line.strip().split(",")

                if roll == search_roll:
                    name = input("Enter new name: ")
                    batch = input("Enter new batch: ")
                    file.write(f"{roll},{name},{batch}\n")
                    updated = True
                else:
                    file.write(line)

        if updated:
            print("Student updated successfully!")
        else:
            print("Student not found.")

    except FileNotFoundError:
        print("No student file found.")


def delete_student():
    search_roll = input("Enter roll number to delete: ")
    deleted = False

    try:
        with open(FILE_NAME, "r") as file:
            students = file.readlines()

        with open(FILE_NAME, "w") as file:
            for line in students:
                roll, name, batch = line.strip().split(",")

                if roll != search_roll:
                    file.write(line)
                else:
                    deleted = True

        if deleted:
            print("Student deleted successfully!")
        else:
            print("Student not found.")

    except FileNotFoundError:
        print("No student file found.")


def student_management_system():
    while True:
        print("\n--- Student Data Management System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student Profile")
        print("5. Delete Student Data")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Exiting Student Management System.")
            break
        else:
            print("Invalid Choice")


student_management_system()