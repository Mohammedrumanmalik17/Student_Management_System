Student ={}

while True:
    print("---Student Manager App----")
    print("1.Create Student")
    print("2. View Student")
    print("3. Check result")
    print("4. Exit")
    
    choice = input("Enter your choice :")
    
    if choice =="1":
        name = input("Enter student name :")
        marks= int(input("Enter the marks scored by student :"))
        Student[name]=marks
        
        print(f"{name} successfully added ...")
        
    elif choice =="2":
        if not Student:
            print("No student found")
        else:
            for name,marks in Student.items():
                print(f"{name}: {marks}")
                
    elif choice == "3":
        name = input("Enter the student name")
        
        if name in Student:
            marks=Student[name]
            
            if marks>=40:
                print("PASS")
            else:
                print("FAIL")
        else:
            print("Student not found")
            
    elif choice=="4":
        print("Exiting ....")
        break
    else:
        print("Invalid input choice")
            
        
               