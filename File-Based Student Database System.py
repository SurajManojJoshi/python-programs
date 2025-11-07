#Students Data base
#Student add names 
def add():
    #Students input 
    name=input("Enter the name of Students:")
    age=int(input("Enter the age of student:"))
    rollno=int(input("Enter the roll number of student:"))
    course=input("My course is :")
    #file creation and the adding detiled of students in the file 
    with open("Students.txt","a",encoding="utf-8") as file:
        file.write(f"Hello, my name is {name}. I am {age} years old, my roll number is {rollno}, and I am currently pursuing {course}.\n")
#view the student detils 
def view():
    with open("Students.txt","r",encoding="utf-8") as file:
        data=file.read()
        print(data)#Data print
#To search Student
def search():
    serach_student=input("Enter the name of student:").lower()#Serarching varible 
    with open("Students.txt","r") as file:
        file.seek(0)
        data=file.read().lower()
        if  serach_student in data:
            print("Student is found.")
        else:
            print("Students is nt found.")
def delete_student():
    name_to_delete = input("Enter the name of student: ").lower()
    new_data = ""       # stores all lines we want to keep
    found = False       # to track if we found the record

    # Step 1: Read all lines
    with open("Students.txt", "r", encoding="utf-8") as file:
        while True:
            line = file.readline()
            if not line:      # end of file
                break
            if name_to_delete not in line.lower():
                new_data += line
            else:
                print("🗑️ Deleted record:", line.strip())
                found = True

    # Step 2: Write only remaining lines
    with open("Students.txt", "w", encoding="utf-8") as file:
        file.write(new_data)

    # Step 3: Result message
    if found:
        print("✅ Record deleted successfully!\n")
    else:
        print("❌ No record found with that name.\n")


tap=True
while tap:
        print("""
    ╔════════════════════════════════════════════════════════╗
    ║              📘 STUDENT RECORD MANAGER                 ║
    ╠════════════════════════════════════════════════════════╣
    ║  [1] ➤ Add New Student Information                     ║
    ║  [2] ➤ View All Student Records                        ║
    ║  [3] ➤ Search for a Student by Name                    ║
    ║  [4] ➤ Delete a Student's Information                  ║
    ║  [5] ➤ Exit the Application                            ║
    ╚════════════════════════════════════════════════════════╝
    """)
        choice=int(input("Enter your choice 1-5:"))
        if choice==1:
            add()
            text="Add New Student Information."
            print(text.center(40, "-"))
            tap=True
        elif choice==2:
            view()
            text="View All Student Records."
            print(text.center(40, "-"))
            tap=True
        elif choice==3:
            text="Search for a Student by Name."
            print(text.center(40, "-"))
            search()
        elif choice==4:
            
            text="Delete a Student’s Information."
            print(text.center(40, "-"))
            delete_student()
            tap=True
        else :
            text="Exit the Application."
            print(text.center(40, "-"))
            tap=False
  



        
        
        
