from student import Student

students = []

def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    course = input("Enter Course: ")

    s = Student(roll, name, course)
    students.append(s)

    print("Student Added Successfully!")

def display_students():
    for s in students:
        s.display()
        print("----------------")
def search_student():
    roll = input("Enter Roll Number to Search: ")

    for s in students:
        if s.roll_no == roll:
            s.display()
            return

    print("Student Not Found")
while True:
    print("\n1. Add Student")
    print("2. Display Students")
    print("3. Exit")
    print("4. Search Student")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        break
    elif choice == "4":
        search_student()
    else:
        print("Invalid Choice")