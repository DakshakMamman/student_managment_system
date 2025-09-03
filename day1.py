students_db = {}
student_id = 1

def start():
    while True:
        print("""
        1. Add student
        2. Delete student
        3. Update student
        4. Get student record
        5. Display all students records
        6. Exit
        """)
        user_choice = int(input(": "))
        if user_choice == 1:
            add_student()
        elif user_choice == 6:
            break
        else:
            print("Option not implemented yet.")

def add_student():
    global student_id  
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    department = input("Enter department: ")
    students_db[student_id] = {
        "name": name,
        "age": age,
        "department": department
    }
    print(f"Student added with ID: {student_id}")
    student_id += 1 
    print(students_db)

start()

