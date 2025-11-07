# 📜 Problem Statement:
# You are required to create a small console-based To-Do List App that helps users manage their daily tasks efficiently.
# Each task entered by the user should be stored in a text file (tasks.txt) so that the data remains saved even after the program is closed.
# The app should allow users to perform three main operations:
# 1)Add a new task
# 2)View all tasks
# 3)Delete a completed task

def Add_a_new_task():#To add new tasks
    
    task=input("Enter the task you want to add:" )
    with open("To-Do-text.txt","a") as f:
        f.write(task+"\n")
        print("Tasks added!")
def View_all_tasks():#To view all tasks 
    with open("To-Do-text.txt","r") as f:
        
        print("All tasks.")
        print(f.read())


def delete_task():
    task_u_wanted_delete = input("Enter the task you want to delete: ").strip().lower()
    new_data = ""
    found = False

    with open("To-Do-text.txt", "r") as f:
        while True:
            data = f.readline()
            if not data:  # End of file
                break
            # Remove newline and compare in lowercase
            if data.strip().lower() == task_u_wanted_delete:
                found = True  # Task found, skip adding it
                continue
            new_data += data  # Keep all other tasks

    with open("To-Do-text.txt", "w") as f:  # Overwrite file
        f.write(new_data)

    if found:
        print("✅ Task deleted successfully!\n")
    else:
        print("❌ No task found with that name.\n")

while True:
    print("""
    ╔════════════════════════════════════════════════════════════╗
    ║                   ✅ TO-DO LIST MANAGER                    ║
    ╠════════════════════════════════════════════════════════════╣
    ║  [1] ➤ Add a New Task                                      ║
    ║  [2] ➤ View All Tasks                                      ║
    ║  [3] ➤ Delete a Completed Task                             ║
    ║  [4] ➤ Exit the Application                                ║
    ╚════════════════════════════════════════════════════════════╝
    """)

    choice=int(input("Enter your choice between 1-4:"))
    if choice==1:
         Add_a_new_task()
    elif choice==2:
         View_all_tasks()
    elif choice==3:
         delete_task()
    elif choice==4:
        print("Thanku!")
        break
         