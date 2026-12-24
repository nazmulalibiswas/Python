import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("To Do List Application")
root.geometry("500x400")

heading = tk.Label(
  root,
  text = "To Do List App by @nazmulalibiswas",
  font = ("Arial", 22, "bold"),
  anchor="w",
  justify="left",
)
heading.pack(pady=15)

#Task Entry - Input
entry = tk.Entry(
  root,
  font=("Arial", 14),
  width=30,
)
entry.pack(pady=10)

task_list = tk.Listbox(
  root,
  font=("Arial", 13),
  width=30
)
task_list.pack(pady=10)

#ADD Task Function
def add_task():
  task = entry.get().strip()

  if task:
    task_list.insert(tk.END, "[] " + task)
    entry.delete(0, tk.END)
  else:
    messagebox.showwarning(
      'warning',
      "Please enter a task!"
    )
#Complete task Function
def complete_task():
  selected = task_list.curselection()

  if selected:
    index = selected[0]
    task = task_list.get(index)

    if task.startswith("[]"):
      task = "[✓] + Your task is complete"
    else:
      task = "[ ] + Pleas complete your task"
    task_list.delete(index)
    task_list.insert(index, task)

  else:
    messagebox.showwarning(
      "Warning",
      "Please select a task!"
    )

#Delete task Function
def delete_task():
  selected = task_list.curselection()

  if selected:
    task_list.curselection()

    if selected:
      task_list.delete(selected[0])
    else: 
      messagebox.showwarning(
        "Warning",
        "Please select a task",
      )

# Add and Delete buttons
add_button = tk.Button(
  root,
  text="Add",
  command=add_task,
)
add_button.pack(pady=5)

complete_button = tk.Button(
  root,
  text="Complete",
  command=complete_task,
)
complete_button.pack(pady=5)

delete_button = tk.Button(
  root,
  text="Delete Task",
  command=delete_task,
)
delete_button.pack(pady=5)

#application run for this function using
root.mainloop()