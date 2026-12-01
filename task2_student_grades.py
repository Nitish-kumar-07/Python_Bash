student_grades={
    "Nitish": "A",
}

while True:
    print("\n--- Student Grades Menu ---")
    print("1. Add a new student and grade")
    print("2. Update an existing student's grade")
    print("3. Print all student grades")
    print("4. Exit")

    choice = input( "Enter your choice (1-4) :- ")

    match choice:
        case "1":
            name= input("Enter Student Name :- ")
            if name in student_grades:
                print(f"{name} already exist with grade {student_grades[name]}")
            else:
                grade = input("Enter Grade :-").upper()
                student_grades[name] = grade
                print(f" Added {name} with graded {grade}")

        case "2":
            name= input("Enter Student name to update")
            if name in student_grades:
                grade = input("Enter new Grade :- ")
                student_grades[name] = grade.upper()
                print(f"Updated {name} grade to {grade}")
            else:
                print(f"{name} not found")

        case "3":
            print("\n--- All Student Grades ---")
            for name , grade in student_grades.items():
                print(f"{name} : {grade}")

        case "4":
            print("Exiting progran")
            break
