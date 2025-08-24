import tkinter as tk

# --- Main Application Window ---
root = tk.Tk()
root.title("To-Do List")

# --- Functions ---
# Add a new task
def add_task():
    task = entry.get()
    if task:
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)

# Delete selected task
def delete_task():
    selected = listbox.curselection()
    if selected:
        listbox.delete(selected[0])

# --- Widgets ---
# Entry box to type task
entry = tk.Entry(root, width=40)
entry.pack(pady=10)

# Button to add task
add_btn = tk.Button(root, text="Add Task", command=add_task)
add_btn.pack(pady=5)

# Listbox to show tasks
listbox = tk.Listbox(root, width=40, height=10)
listbox.pack(pady=10)

# Button to delete selected task
del_btn = tk.Button(root, text="Delete Selected", command=delete_task)
del_btn.pack(pady=5)

# --- Start the GUI loop ---
root.mainloop()
