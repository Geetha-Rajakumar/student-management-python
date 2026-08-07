print("============================")
print("     Student Management    ")
print("============================")
print("1. Add Students")
print("2. View Students")
print("3. Search Students")
print("4. Delete Students")
print("5. Exit")
while True:

    choice = input("Enter Your Choice: ")

    if choice == "1":
        name = input("Enter Student Name: ")
        file = open("student.txt", "a")
        file.write(name + "\n")
        file.close()
        print("Student Added Successfully")
    elif choice == "2":
        file = open("student.txt", "r")
        print("======Students List=======")
        print(file.read())
        file.close()
    elif choice == "3":
        file = open("student.txt" , "r")
        found = False
    
        search_name = input("Enter the student to search: ")
        for student in file:
            if student.strip() == search_name:
                found = True
                break
        file.close()
        print(" ======= search for a student =========")
        if found:
            print("Student Found")
        else :
            print("Student Not Found")
    elif choice == "4":
        file = open("student.txt", "r")
        students = file.readlines()
        file.close()
        del_stu = input("Enter student to delete: ")
        found = False
        for student in students:
            
            if del_stu == student.strip():
                students.remove(student)
                found = True
                break
        if found:
            print("Student Deleted Successfully")
        else:
            print("Student Not Found")
        file = open("student.txt", "w")
        for student in students:
            file.write(student)
        file.close()
    elif choice == "5":
        print("Thank you for choosing student management")
        break
    else:
        print("Invalid Choice")
    
