student_db = {}

def start():
    while True:
        print('''
        1. Add student
        2. Delete student
        3. Update student record
        4. Get a student
        5. Display all students record
        6. Search for student by name
	7. count all student
	8. fliter student by age
        9. Exit
        ''')

        user_choice = int(input("Enter your choice: "))

        if user_choice == 1:
            add_student()
        elif user_choice == 2:
            delete_student_id()
        elif user_choice == 3:
            student_update()
        elif user_choice == 4:
            get_student()
        elif user_choice == 5:
            display_student()
        elif user_choice == 6:
            search_student_by_name()
        elif user_choice == 7:
            count_students()
        elif user_choice == 8:
            filter_by_age()
        elif user_choice == 9:
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

def add_student():
    name = input("Enter name: ")
    age = int(input("Enter student age: "))
    dpt = input("Enter department: ")
    key = len(student_db) + 1
    student_db[key] = {"name": name, "age": age, "dpt": dpt}
    print("Student added successfully.")
    print(student_db)

def delete_student_id():
    student_id = int(input("Enter student ID to delete: "))
    if student_id in student_db:
        del student_db[student_id]
        print(f"Student with ID {student_id} deleted successfully.")
    else:
        print("No record found.")

def student_update():
    update_record = int(input("Enter student ID to update: "))

    if update_record in student_db:
        print('''
        1. Update name
        2. Update age
        3. Update department
        ''')
        update_choice = int(input("Your choice: "))

        if update_choice == 1:
            name_choice = input("Enter new name: ")
            student_db[update_record]["name"] = name_choice
        elif update_choice == 2:
            age_choice = int(input("Enter new age: "))
            student_db[update_record]["age"] = age_choice
        elif update_choice == 3:
            dept_choice = input("Enter new department: ")
            student_db[update_record]["dpt"] = dept_choice
        else:
            print("Invalid update choice.")
            return

        print("Updated DB:", student_db)
    else:
        print("ID does not exist.")

def get_student():
    student_id = int(input("Enter student ID: "))
    if student_id in student_db:
        print(f"Student with ID {student_id}: {student_db[student_id]}")
    else:
        print("No record found.")

def display_student():
    if not student_db:
        print("No student records to display.")
        return

    for key, value in student_db.items():
        print(f"ID: {key}")
        for sub_key, sub_value in value.items():
            print(f"{sub_key}: {sub_value}")

def search_student_by_name():
    search_name = input("Enter student name: ")
    for student_id, student in student_db.items():
        if student["name"] == search_name:
            print(f"Student with Name {search_name}: {student}")
            return
    print("No record found.")

def count_students():
    print(f"Total number of students: {len(student_db)}")

start()



