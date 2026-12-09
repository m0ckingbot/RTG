

# TODO: Load and save tasks so they survive after the program closes.
tasks =[]
done = []


def show_menu():
    # TODO: Accept commands without worrying about capitalization (for example, exit or Exit).
    print("add","view","complete","delete","Exit")
    command = input("command?")
    match command :
        case "add" :
            add_task(tasks)
        case "view":
            view_tasks(tasks)
        case "complete":
            complete_task(tasks)
        case "delete":
            delete_task(tasks)
        case "Exit":
            return
        case _:
            print("unkown command")



def add_task(tasks):
    # TODO: Reject blank task names.
    tasks.append(input("add?"))

def view_tasks(tasks):
    # TODO: Show tasks one per line with numbers, and handle an empty list.
    print(tasks)

def complete_task(tasks):
    # TODO: Check that the selected task exists before removing it; consider IDs for duplicates.
    complete = input()
    tasks.remove(complete)
    done.append(complete)

def delete_task(tasks):
    # TODO: Check that the selected task exists before removing it.
    tasks.remove(input("delete?"))

def main():
 # TODO: Use consistent indentation and stop the loop when the user chooses Exit.
 while 1:

    for task in tasks :
        print(task,"[]")
    for task in done :
        # TODO: Print this task rather than the whole completed-task list.
        print(done,"[X]")
    show_menu()

    

# TODO: Start the app only when this file is run directly, not when it is imported.
main()
