from task import delete_task, complete_task, create_task
from storage import load_tasks, save_tasks


def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    for index, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{index}. {task['title']} - {status}")
        

def show_menu():
    print("\n --- Task Manager ---")
    print("1. Create a Task")
    print("2. View a Task")
    print("3. Complete a Task")
    print("4. Delete a Task")
    print("5. Exit")

def select_task(tasks):
    if not tasks :
        print("no tasks are available")
        return None
    
    view_tasks(tasks)


    try : 
        selected = int(input("Which Task do you want to select? "))

        if 1<= selected <= len(tasks) :
            return tasks[selected -1]["id"]
        
        print("invalid input")

    except ValueError :
        print("Enter a valid number")

    return None



def main():
    tasks = load_tasks()

    while True:
        show_menu()
       
        choice = input("Enter your choice: ")

        if choice == "1":
            title = input("What is the Task ")
            tasks.append(create_task(title))
            save_tasks(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            id = select_task(tasks)
            complete_task(id, tasks)
            save_tasks(tasks)

        elif choice == "4":
            id = select_task(tasks)
            delete_task(id, tasks)
            save_tasks(tasks)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")

        


if __name__ == "__main__":
    main()

