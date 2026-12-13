import tkinter as tk
from task import create_task, delete_task, complete_task
from storage import save_tasks, load_tasks
from tkinter import messagebox
from tkinter import ttk
import customtkinter as ctk
from PIL import Image
from pathlib import Path


BG_COLOR = "#111827"
FRAME_COLOR = "#1c2533"
TEXT_COLOR = "#f5f5f7"
MUTED_COLOR = "#98a2b3"
SUCCESS_COLOR = "#81b89a"
DANGER_COLOR = "#ce8589"
WARNING_COLOR = "#c9b17c"
PRIMARY_COLOR = "#3974c6"
PRIMARY_A_COLOR = "#3063ab"
BORDER_COLOR = "#2c3645"

ASSETS_PATH = Path(__file__).resolve().parent / "assets"

title_image = ctk.CTkImage(
    light_image=Image.open(ASSETS_PATH / "title.png"),
    size=(540, 180)
)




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

label = ctk.CTkLabel(root,image=title_image, text="", font=("Arial", 24), fg_color="transparent")
label.pack(pady=10)

input_frame = ctk.CTkFrame(
    root,
    fg_color=FRAME_COLOR,
    height=48,
    corner_radius=14

)

input_frame.pack(fill="x", padx=40, pady=10)
input_frame.pack_propagate(False)



add = ctk.CTkButton(
    input_frame,
    text="+ Add Task",
    command=add_task,
    width=150,
    height=48,
    corner_radius=14,
    fg_color=PRIMARY_COLOR,
    hover_color=PRIMARY_A_COLOR,
    text_color=TEXT_COLOR,
    font=("Arial", 14, "bold"),
    bg_color=FRAME_COLOR
)

add.pack(side="right")
entry = ctk.CTkEntry(input_frame, height=40,fg_color="transparent",border_width=0,corner_radius=0, text_color=TEXT_COLOR,placeholder_text="Add a new task...",placeholder_text_color=MUTED_COLOR, font=("Arial", 16), bg_color= FRAME_COLOR)
entry.pack(padx=(15,0), side="left", expand=True, fill="x")

def create_task_row(parent, task):
    row = ctk.CTkFrame(parent, fg_color=FRAME_COLOR, corner_radius=12, height=55)
    row.pack(fill="x", padx=10, pady=5)

    label = ctk.CTkLabel(
        row,
        text=task["title"],
        text_color=TEXT_COLOR,
        fg_color="transparent",
        font=("Arial", 14),
        anchor="w"
        
        )
    label.pack(side="left", padx = 12, pady = 10)

    delete_button = ctk.CTkButton(
    row,
    text="✕",
    width=32,
    height=32,
    corner_radius=8,
    fg_color="#7f1d1d",
    hover_color="#991b1b",
    text_color=DANGER_COLOR,
    font=("Arial", 16, "bold"),
    command=lambda: remove_task(task["id"])
     )

    delete_button.pack(side="right", padx=(3, 8), pady=8)

    if not task["completed"]:

        complete_button = ctk.CTkButton(
    row,
    text="✓",
    width=32,
    height=32,
    corner_radius=8,
    fg_color="#14532d",
    hover_color="#166534",
    text_color=SUCCESS_COLOR,
    font=("Arial", 16, "bold"),
    command=lambda: complete__task(task["id"])
)
        complete_button.pack(side="right", padx=(3, 8), pady=8)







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













tasks_frame = ctk.CTkFrame(
    root,
    fg_color="transparent",
    corner_radius=0
)
tasks_frame.pack(fill="both", expand=True, padx=20, pady=10)
tasks_frame.columnconfigure(index=1, weight=1, uniform="group" )
tasks_frame.columnconfigure(index=0, weight=1, uniform="group" )
tasks_frame.rowconfigure(0, weight=1 )






done_container = ctk.CTkScrollableFrame(
                          tasks_frame,
                          fg_color=BG_COLOR,
                          corner_radius=16,
                          border_width=1,
                          border_color=BORDER_COLOR,
                          scrollbar_fg_color=BG_COLOR,
                          scrollbar_button_color=BORDER_COLOR,
scrollbar_button_hover_color=MUTED_COLOR,
                           )
done_container.grid(
    row = 0,
    column = 1,
    sticky = "nsew",
    padx = 8
)
done_title = ctk.CTkLabel(
    done_container,
    text="✓ Completed",
    text_color=SUCCESS_COLOR,
    font=("Arial", 20, "bold"),
    height= 36
)

done_title.pack(pady=(15, 10))

done_frame = ctk.CTkFrame(
    done_container,
    fg_color="transparent",
    corner_radius=0
)
done_frame.pack(
    fill="both",
    expand=True,
    padx=5,
    pady=(0, 10)
)


pending_container = ctk.CTkScrollableFrame(
                         tasks_frame,
                         fg_color=BG_COLOR,
                         corner_radius=16,
                         border_width=1,
                         border_color=BORDER_COLOR,
                         scrollbar_fg_color=BG_COLOR,
                         scrollbar_button_color=BORDER_COLOR,
                         scrollbar_button_hover_color=MUTED_COLOR
)
pending_container.grid(
    row = 0,
    column = 0,
    sticky = "nsew",
    padx = 8
)
pending_title = ctk.CTkLabel(
    pending_container,
    text="◷ Pending",
    text_color=WARNING_COLOR,
    font=("Helvetica", 20, "bold"),
    height = 36
)

pending_title.pack(pady=(15, 10))

pending_frame = ctk.CTkFrame(
    pending_container,
    fg_color="transparent",
    corner_radius=0
)
pending_frame.pack(
    fill="both",
    expand=True,
    padx=5,
    pady=(0, 10)
)










refresh_tasks()
root.mainloop()
