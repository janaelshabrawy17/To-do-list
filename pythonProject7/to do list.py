import tkinter as tk
from tkinter import messagebox

def add_task():
    task = task_entry.get()
    if task != "":
        tasks_listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Please enter a task to add.")

def delete_task():
    try:
        selected_task_index = tasks_listbox.curselection()[0]
        tasks_listbox.delete(selected_task_index)
    except:
        messagebox.showwarning("Warning", "Please select a task to delete.")

def save_tasks():
    tasks = tasks_listbox.get(0, tasks_listbox.size())
    with open("tasks.txt", "w") as f:
        for task in tasks:
            f.write(task + "\n")
    messagebox.showinfo("Saved", "Tasks saved to tasks.txt")

def load_tasks():
    try:
        with open("tasks.txt", "r") as f:
            tasks = f.readlines()
        for task in tasks:
            tasks_listbox.insert(tk.END, task.strip())
    except FileNotFoundError:
        pass

root = tk.Tk()
root.title("To-Do List")
root.geometry("400x450")
root.config(bg="gray")

task_entry = tk.Entry(root, width=30, font=("Arial", 14))
task_entry.pack(pady=10)

add_button = tk.Button(root, text="Add Task", width=15, command=add_task, bg="lightgray")
add_button.pack(pady=5)

delete_button = tk.Button(root, text="Delete Task", width=15, command=delete_task, bg="lightgray")
delete_button.pack(pady=5)

save_button = tk.Button(root, text="Save Tasks", width=15, command=save_tasks, bg="lightgray")
save_button.pack(pady=5)

tasks_listbox = tk.Listbox(root, width=40, height=15, selectmode=tk.SINGLE, font=("Arial", 12), bg="white")
tasks_listbox.pack(pady=10)

load_tasks()
root.mainloop()
