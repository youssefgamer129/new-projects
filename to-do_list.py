# List to store tasks
tasks = []

while True:
    # Function to add a new task
    print("----To-Do List Menu----")
    print("1.Add a new task")
    print("2.View all tasks")
    print("3.Delete a task")
    print("4.Edit a task")
    print("5.Exit")
    
    choice = input("Enter your choice:")

    if choice=="1":
        task = input("Enter the task to add:")
        tasks.append(task)
        print("Task added successfully")

    elif choice=="2":
        if tasks == []:
            print("No tasks available")
        else:
            print("Your tasks are:")
            for i in range(len(tasks)):
                print(f"{i+1}.{tasks[i]}")

    elif choice=="3":
        if tasks == []:
            print("No tasks available")
        else:
            print("Your tasks are:")
            for i in range(len(tasks)):
                print(f"{i+1}.{tasks[i]}")
            num = int(input("Enter the task number to delete:")) - 1
            if 0 <= num < len(tasks):
                tasks.pop(num)
                print("Task deleted successfully")
            else:
                print("Invalid task number")

    elif choice=="4":
        if tasks == []:
            print("No task available")
        else: 
            for i in range(len(tasks)):
                print(f"{i+1}.{tasks[i]}")
            num = int(input("Enter the task number to edit:")) - 1
            if 0 <= num < len(tasks):
                new_task = input("Enter the new task:")
                tasks[num] = new_task
                print("Task edited successfully")
            else:
                print("Invalid task number")

    elif choice=="5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice, please try again")