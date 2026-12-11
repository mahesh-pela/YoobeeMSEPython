import database

# student management system 
while True:
    print("\n********* Welcome to the Student Management System *********")
    print("Select the option below to perform the operations")
    print("1. Add a student")
    print("2. Search a student")
    print("3. Update a student record")
    print("4. Delete a student record")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ").strip()

    if choice == "1":
        name = input("Enter the student name: ")
        address = input("Enter the student address: ")
        age = int(input("Enter the student age: "))

        database.add_student(name, address, age)

    #search student record
    elif choice == "2":
        name = input("Enter the student name: ")

        database.search_student(name)

    # update student record
    elif choice == "3":
        student_id = input("Enter the student id: ")
        name = input("Enter the student name: ")
        address = input("Enter the student address: ")
        age = int(input("Enter the student age: "))

        database.update_student(student_id, name, address, age)

    # delete student record
    elif choice == "4":
        student_id = input("Enter the student id: ")

        database.delete_student(student_id)


    elif choice == "5":
        print("Thank you for using the system")
        break

    else:
        print("Invalid choice. Enter a choice from 1-5")

database.conn.close()