import tkinter as tk
import json
import os

# ---- Data File ----
DATA_FILE = "todo_tasks.json"

# ---- Load tasks from file ----
def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

# ---- Save tasks to file ----
def save_tasks():
    tasks = listbox.get(0, tk.END)
    with open(DATA_FILE, "w") as f:
        json.dump(list(tasks), f)

# ---- Add a task ----
def add_task():
    task = entry.get()
    if task.strip() == "":
        return
    listbox.insert(tk.END, "✅  " + task)
    entry.delete(0, tk.END)
    save_tasks()

# ---- Delete selected task ----
def delete_task():
    selected = listbox.curselection()
    if selected:
        listbox.delete(selected)
        save_tasks()

# ---- Clear all tasks ----
def clear_all():
    listbox.delete(0, tk.END)
    save_tasks()

# ---- Main Window ----
root = tk.Tk()
root.title("My Todo App")
root.geometry("450x600")
root.configure(bg="#1e1e2e")
root.resizable(False, False)

# ---- Title ----
tk.Label(
    root,
    text="📝 My Todo List",
    font=("Arial", 24, "bold"),
    bg="#1e1e2e",
    fg="#ffffff"
).pack(pady=20)

# ---- Input Frame ----
frame = tk.Frame(root, bg="#1e1e2e")
frame.pack(pady=10)

entry = tk.Entry(
    frame,
    width=25,
    font=("Arial", 13),
    bg="#2e2e3e",
    fg="#ffffff",
    insertbackground="white",
    relief="flat",
    bd=8
)
entry.pack(side=tk.LEFT, padx=5)

tk.Button(
    frame,
    text="➕ Add",
    font=("Arial", 12, "bold"),
    bg="#7c3aed",
    fg="white",
    relief="flat",
    padx=12,
    pady=5,
    cursor="hand2",
    command=add_task
).pack(side=tk.LEFT)

# ---- Task Listbox ----
listbox = tk.Listbox(
    root,
    width=38,
    height=12,
    font=("Arial", 12),
    bg="#2e2e3e",
    fg="#ffffff",
    selectbackground="#7c3aed",
    selectforeground="#ffffff",
    relief="flat",
    bd=10,
    highlightthickness=0
)
listbox.pack(pady=15)

# ---- Buttons ----
tk.Button(
    root,
    text="🗑  Delete Selected",
    font=("Arial", 11, "bold"),
    bg="#dc2626",
    fg="white",
    relief="flat",
    padx=15,
    pady=8,
    cursor="hand2",
    command=delete_task
).pack(pady=5)

tk.Button(
    root,
    text="🧹  Clear All",
    font=("Arial", 11),
    bg="#374151",
    fg="white",
    relief="flat",
    padx=15,
    pady=8,
    cursor="hand2",
    command=clear_all
).pack(pady=5)

# ---- Footer ----
tk.Label(
    root,
    text="Tasks are saved automatically 💾",
    font=("Arial", 9),
    bg="#1e1e2e",
    fg="#6b7280"
).pack(pady=15)

# ---- Load saved tasks on startup ----
for task in load_tasks():
    listbox.insert(tk.END, task)

# ---- Press Enter to add task ----
root.bind("<Return>", lambda event: add_task())

root.mainloop()
