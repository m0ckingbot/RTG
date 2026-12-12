import tkinter as tk
from task import create_task, delete_task, complete_task
from storage import save_tasks, load_tasks
from tkinter import messagebox
from tkinter import ttk

BG_COLOR = "#111827"
FRAME_COLOR = "#1e293b"
TEXT_COLOR = "#f8fafc"
MUTED_COLOR = "#94a3b8"
SUCCESS_COLOR = "#4ade80"
DANGER_COLOR = "#f87171"
WARNING_COLOR = "#fbbf24"
PRIMARY_COLOR = "#2563eb"
PRIMARY_A_COLOR = "#1d4ed8"




root = tk.Tk()
tasks = load_tasks()

style = ttk.Style()
style.theme_use("clam")


root.title("Task Manager")
root.geometry("850x600")
root.minsize(650, 450)
root.configure(bg = BG_COLOR)

style.configure(
    "Add.TButton",
    background=PRIMARY_COLOR,
    foreground=TEXT_COLOR,
    font=("Arial", 14, "bold"),
    borderwidth=0,
    padding=(15, 10)
)

style.map(
    "Add.TButton",
    background=[("active", PRIMARY_A_COLOR)]
)



def add_task():
    t = entry.get().strip()
    if not t :
        messagebox.showerror("Error", "cannot add empty text")
        return
    tasks.append(create_task(t))
    save_tasks(tasks)
    entry.delete(0, tk.END)
    refresh_tasks()

label = tk.Label(root, text="My Tasks", font=("Arial", 24))
label.pack(pady=10)

input_frame = tk.Frame(root, bg=BG_COLOR )
input_frame.pack(fill="both", expand=False, padx = 40, pady = 5)


add = ttk.Button(
    input_frame,
    text="+ Add Task",
    command=add_task,
    style="Add.TButton"
)

add.pack(side="right", padx=(10, 0))
entry = tk.Entry(input_frame, width=20, bg=FRAME_COLOR, fg=TEXT_COLOR, insertbackground=TEXT_COLOR, font=("Arial", 16), relief="flat")
entry.pack(pady=20, side="left", expand=True, fill="x")

def create_task_row(parent, task):
    row = tk.Frame(parent)
    row.pack(fill="x", padx=5, pady=5)

    label = tk.Label(row, text=task["title"])
    label.pack(side="left")

    delete_button = ttk.Button(
        row,
        text="✕",
        style="Delete.TButton",
        width=3,
        command=lambda: remove_task(task["id"])
)

    delete_button.pack(side="right", padx=3)

    if not task["completed"]:
        complete_button = ttk.Button(
        row,
        text="✓",
        style="Complete.TButton",
        width=3,
        command=lambda: complete__task(task["id"])
) 
        complete_button.pack(side="right", padx=3)






def refresh_tasks():
    for widget in done_frame.winfo_children():
        widget.destroy() 
    for widget in pending_frame.winfo_children():
        widget.destroy()
    for task in tasks:
        if task["completed"]:
            create_task_row(done_frame, task)
        else:
            create_task_row(pending_frame, task)





def remove_task(task_id):
    
    if messagebox.askyesno("Confirm Deletion", "Are you sure you want to delete this task") and delete_task(task_id, tasks) :
        save_tasks(tasks)
        refresh_tasks()

def complete__task(task_id):
    if complete_task(task_id, tasks ):
        save_tasks(tasks)
        refresh_tasks()




style.configure(
    "Delete.TButton",
    background=FRAME_COLOR,
    foreground=DANGER_COLOR,
    font=("Arial", 14),
    borderwidth=0,
    padding=5
)

style.configure(
    "Complete.TButton",
    background=FRAME_COLOR,
    foreground=SUCCESS_COLOR,
    font=("Arial", 14),
    borderwidth=0,
    padding=5
)

style.map(
    "Delete.TButton",
    background=[("active", "#7f1d1d")]
)

style.map(
    "Complete.TButton",
    background=[("active", "#14532d")]
)









tasks_frame = ttk.Frame(root)
tasks_frame.pack(fill="both", expand=True, padx=20, pady=10)
tasks_frame.columnconfigure(index=1, weight=1, uniform="group" )
tasks_frame.columnconfigure(index=0, weight=1, uniform="group" )
tasks_frame.rowconfigure(0, weight=1 )






done_frame = tk.LabelFrame(tasks_frame, text="Completed",bg=BG_COLOR, font= ("Arial", 16 , "bold"), fg=SUCCESS_COLOR)
done_frame.grid(row=0,column=1,sticky="nsew")


pending_frame = tk.LabelFrame(tasks_frame, text="Current", bg=BG_COLOR, font = ("Arial", 16 , "bold"), fg = WARNING_COLOR)
pending_frame.grid(row=0, column=0, sticky="nsew")








refresh_tasks()
root.mainloop()
